
from crewai import Crew, Process

from src.agents.data_analyst import create_data_analyst
from src.agents.business_researcher import create_business_researcher
from src.agents.strategist import create_strategist

from src.agents.llm_config import get_crewai_llm

from src.agents.tasks import (
    create_data_analysis_task,
    create_business_research_task,
    create_strategy_task
)

from src.rag.retriever import retrieve_documents


def run_specialist_analysis(question: str, analytics_data: dict):

    # 1. Retrieve relevant knowledge
    documents = retrieve_documents(question, top_k=3)

    knowledge_context = "\n\n".join(
        f"Source: {doc['source']}\n"
        f"Similarity: {doc['similarity']:.3f}\n"
        f"Content:\n{doc['content']}"
        for doc in documents
    )

    if not knowledge_context:
        knowledge_context = "No relevant documents retrieved."

    # 2. Initialize LLM and agents
    llm = get_crewai_llm()

    analyst = create_data_analyst(llm)
    researcher = create_business_researcher(llm)
    strategist = create_strategist(llm)

    # 3. Create sequential tasks
    analysis_task = create_data_analysis_task(analyst)

    research_task = create_business_research_task(
        researcher,
        context=[analysis_task]
    )

    strategy_task = create_strategy_task(
        strategist,
        context=[analysis_task, research_task]
    )

    # 4. Build the specialist crew
    crew = Crew(
        agents=[analyst, researcher, strategist],
        tasks=[
            analysis_task,
            research_task,
            strategy_task
        ],
        process=Process.sequential,
        verbose=True
    )

    # 5. Execute
    result = crew.kickoff(
        inputs={
            "question": question,
            "analytics_data": str(analytics_data),
            "knowledge_context": knowledge_context
        }
    )

    return str(result)
