
from typing import TypedDict, Optional, Any
from time import perf_counter

from langgraph.graph import StateGraph, START, END

from src.ai.gemini_client import ask_marketmind
from src.rag.answer import ask_with_rag
from src.agents.analyst_crew import run_specialist_analysis


# --------------------------------------------------
# 1. SHARED GRAPH STATE
# --------------------------------------------------

class MarketMindState(TypedDict, total=False):
    question: str

    route: str
    reason: str

    analytics_answer: str
    knowledge_answer: str
    specialist_answer: str

    answer: str

    analytics_sources: list
    knowledge_sources: list

    execution_status: str
    executed_nodes: list
    execution_times: dict

    error: Optional[str]


# --------------------------------------------------
# 2. CLASSIFICATION
# --------------------------------------------------

def classify_node(state: MarketMindState) -> dict:
    """
    Determines whether the request requires:
    analytics, RAG, or both.

    Uses the existing Gemini analytics assistant
    for analytics questions and keyword routing
    for knowledge-oriented requests.
    """

    question = state["question"].strip()
    q = question.lower()

    analytics_terms = [
        "revenue", "sales", "orders", "profit",
        "payment", "seller", "product", "category",
        "delivery", "late", "review", "rating",
        "average", "percentage", "top", "highest",
        "lowest", "state", "monthly", "customer",
        "performance", "compare", "trend", "kpi"
    ]

    knowledge_terms = [
        "define", "definition", "explain",
        "what is", "how does", "methodology",
        "metric", "dataset", "limitations",
        "business context", "interpretation",
        "documentation"
    ]

    has_analytics = any(term in q for term in analytics_terms)
    has_knowledge = any(term in q for term in knowledge_terms)

    if has_analytics and has_knowledge:
        route = "both"
        reason = "The question requires verified metrics and business context."

    elif has_analytics:
        route = "analytics"
        reason = "The question primarily requires quantitative analysis."

    elif has_knowledge:
        route = "rag"
        reason = "The question primarily requires documented knowledge."

    else:
        # Default to RAG for general business/documentation questions.
        route = "rag"
        reason = "The question is treated as a knowledge-oriented request."

    return {
        "route": route,
        "reason": reason,
        "executed_nodes": state.get("executed_nodes", []) + ["classify"],
    }


# --------------------------------------------------
# 3. ANALYTICS NODE
# --------------------------------------------------

def analytics_node(state: MarketMindState) -> dict:
    """
    Runs the approved analytics tools through Gemini
    function calling.

    Numeric business facts come from Python/SQL tools,
    not from the LLM's unsupported assumptions.
    """

    start = perf_counter()

    try:
        result = ask_marketmind(state["question"])

        elapsed = round(perf_counter() - start, 3)

        return {
            "analytics_answer": str(result),
            "analytics_sources": ["Approved analytics functions"],
            "execution_times": {
                **state.get("execution_times", {}),
                "analytics": elapsed,
            },
            "executed_nodes": state.get("executed_nodes", []) + ["analytics"],
        }

    except Exception as exc:
        return {
            "analytics_answer": "",
            "error": f"Analytics error: {str(exc)}",
            "execution_status": "failed",
            "executed_nodes": state.get("executed_nodes", []) + ["analytics"],
        }


# --------------------------------------------------
# 4. RAG NODE
# --------------------------------------------------

def rag_node(state: MarketMindState) -> dict:
    """
    Retrieves relevant knowledge-base documents
    and generates a grounded answer.
    """

    start = perf_counter()

    try:
        result = ask_with_rag(
            state["question"],
            return_trace=True,
        )

        # Supports either a dictionary response or
        # a plain-text response from the RAG function.
        if isinstance(result, dict):
            knowledge_answer = (
                result.get("answer")
                or result.get("response")
                or str(result)
            )

            knowledge_sources = (
                result.get("sources")
                or result.get("documents")
                or []
            )
        else:
            knowledge_answer = str(result)
            knowledge_sources = []

        elapsed = round(perf_counter() - start, 3)

        return {
            "knowledge_answer": knowledge_answer,
            "knowledge_sources": knowledge_sources,
            "execution_times": {
                **state.get("execution_times", {}),
                "rag": elapsed,
            },
            "executed_nodes": state.get("executed_nodes", []) + ["rag"],
        }

    except Exception as exc:
        return {
            "knowledge_answer": "",
            "error": f"RAG error: {str(exc)}",
            "execution_status": "failed",
            "executed_nodes": state.get("executed_nodes", []) + ["rag"],
        }


# --------------------------------------------------
# 5. BOTH NODE
# --------------------------------------------------

def both_node(state: MarketMindState) -> dict:
    """
    Runs analytics and RAG for questions requiring
    both quantitative evidence and business context.
    """

    analytics_result = analytics_node(state)

    if analytics_result.get("execution_status") == "failed":
        return analytics_result

    combined_state = {
        **state,
        **analytics_result,
    }

    rag_result = rag_node(combined_state)

    return {
        **analytics_result,
        **rag_result,
        "executed_nodes": (
            state.get("executed_nodes", [])
            + ["classify", "analytics", "rag", "both"]
        ),
    }


# --------------------------------------------------
# 6. SPECIALIST CREWAI NODE
# --------------------------------------------------

def specialist_node(state: MarketMindState) -> dict:
    """
    Invokes the three-agent CrewAI workflow.

    Analyst:
        Examines verified analytics.

    Researcher:
        Interprets metrics using retrieved knowledge.

    Strategist:
        Produces prioritized recommendations.

    CrewAI is used for analytical/strategic questions,
    not every simple question.
    """

    start = perf_counter()

    try:
        analytics_data = {
            "analytics_answer": state.get("analytics_answer", ""),
            "knowledge_answer": state.get("knowledge_answer", ""),
        }

        result = run_specialist_analysis(
            question=state["question"],
            analytics_data=analytics_data,
        )

        elapsed = round(perf_counter() - start, 3)

        return {
            "specialist_answer": str(result),
            "execution_times": {
                **state.get("execution_times", {}),
                "specialist": elapsed,
            },
            "executed_nodes": (
                state.get("executed_nodes", []) + ["specialist"]
            ),
        }

    except Exception as exc:
        return {
            "specialist_answer": "",
            "error": f"CrewAI specialist error: {str(exc)}",
            "execution_status": "failed",
            "executed_nodes": (
                state.get("executed_nodes", []) + ["specialist"]
            ),
        }


# --------------------------------------------------
# 7. ROUTING
# --------------------------------------------------

def route_request(state: MarketMindState) -> str:
    return state.get("route", "rag")


def needs_specialist(state: MarketMindState) -> str:
    """
    Runs CrewAI when the user explicitly requests
    recommendations, strategy, improvements, or
    business actions.

    Simple factual questions skip CrewAI.
    """

    q = state["question"].lower()

    strategy_terms = [
        "recommend",
        "recommendation",
        "strategy",
        "strategies",
        "improve",
        "improvement",
        "action plan",
        "what should",
        "how can we",
        "prioritize",
        "business plan",
        "solutions",
    ]

    if any(term in q for term in strategy_terms):
        return "specialist"

    return "synthesis"


# --------------------------------------------------
# 8. FINAL RESPONSE NODE
# --------------------------------------------------

def synthesis_node(state: MarketMindState) -> dict:
    """
    Builds the final response from available evidence.

    CrewAI output takes priority when the specialist
    workflow was executed.
    """

    specialist_answer = state.get("specialist_answer", "")
    analytics_answer = state.get("analytics_answer", "")
    knowledge_answer = state.get("knowledge_answer", "")

    if specialist_answer:
        final_answer = specialist_answer

    elif analytics_answer and knowledge_answer:
        final_answer = (
            "## Analytics Findings\n\n"
            f"{analytics_answer}\n\n"
            "## Business Context\n\n"
            f"{knowledge_answer}"
        )

    elif analytics_answer:
        final_answer = analytics_answer

    elif knowledge_answer:
        final_answer = knowledge_answer

    else:
        final_answer = (
            "I could not generate a reliable answer from "
            "the available analytics and knowledge sources."
        )

    return {
        "answer": final_answer,
        "execution_status": (
            "failed" if state.get("error") else "completed"
        ),
        "executed_nodes": (
            state.get("executed_nodes", []) + ["synthesis"]
        ),
    }


# --------------------------------------------------
# 9. BUILD LANGGRAPH WORKFLOW
# --------------------------------------------------

def build_marketmind_graph():
    """
    Creates and compiles the MarketMind workflow.
    """

    workflow = StateGraph(MarketMindState)

    workflow.add_node("classify", classify_node)
    workflow.add_node("analytics", analytics_node)
    workflow.add_node("rag", rag_node)
    workflow.add_node("both", both_node)
    workflow.add_node("specialist", specialist_node)
    workflow.add_node("synthesis", synthesis_node)

    # Entry point
    workflow.add_edge(START, "classify")

    # Conditional routing
    workflow.add_conditional_edges(
        "classify",
        route_request,
        {
            "analytics": "analytics",
            "rag": "rag",
            "both": "both",
        },
    )

    # Individual routes decide whether CrewAI is needed
    workflow.add_conditional_edges(
        "analytics",
        needs_specialist,
        {
            "specialist": "specialist",
            "synthesis": "synthesis",
        },
    )

    workflow.add_conditional_edges(
        "rag",
        needs_specialist,
        {
            "specialist": "specialist",
            "synthesis": "synthesis",
        },
    )

    workflow.add_conditional_edges(
        "both",
        needs_specialist,
        {
            "specialist": "specialist",
            "synthesis": "synthesis",
        },
    )

    # Specialist output goes to final response
    workflow.add_edge("specialist", "synthesis")

    workflow.add_edge("synthesis", END)

    return workflow.compile()


# --------------------------------------------------
# 10. COMPILE GRAPH
# --------------------------------------------------

marketmind_graph = build_marketmind_graph()


# --------------------------------------------------
# 11. PUBLIC ENTRY POINT
# --------------------------------------------------

def run_marketmind(question: str) -> dict:
    """
    Main function called by the Streamlit application.

    Example:
        result = run_marketmind(
            "Analyze delivery performance and recommend improvements."
        )

        print(result["answer"])
    """

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Please provide a valid question.")

    initial_state: MarketMindState = {
        "question": question.strip(),
        "route": "",
        "reason": "",
        "analytics_answer": "",
        "knowledge_answer": "",
        "specialist_answer": "",
        "answer": "",
        "analytics_sources": [],
        "knowledge_sources": [],
        "execution_status": "running",
        "executed_nodes": [],
        "execution_times": {},
        "error": None,
    }

    result = marketmind_graph.invoke(initial_state)

    return result
