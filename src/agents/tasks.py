
from crewai import Task


def create_data_analysis_task(agent):

    return Task(
        description="""
Analyze the supplied historical e-commerce data.

Business question:
{question}

Verified analytics results:
{analytics_data}

Your responsibilities:

1. Identify the most important findings.
2. Explain patterns directly supported by the metrics.
3. Identify operational risks and potential opportunities.
4. Suggest practical next steps for further investigation.
5. Distinguish established findings from hypotheses.

STRICT DATA RULES:

- Use only supplied analytics results.
- Never invent or calculate additional metrics unless
  explicitly requested and fully supported by supplied data.
- Do not invent AOV, conversion rates, customer lifetime
  value, market share, or competitor comparisons.
- Currency is Brazilian Real (BRL). Display it as R$.
- The dataset covers 2016 through September 2018.
  Never describe it as current or live.
- Product revenue excludes freight.
- The late delivery rate uses eligible delivered orders.
- Do not interpret average delivery time being lower than
  estimated delivery time as proof that the estimation
  model is inaccurate.
- Do not assume late orders are outliers without
  distribution or segment-level evidence.
- Do not claim that delivery delays cause customer
  dissatisfaction without supporting evidence.
- Recommendations must be framed as proposed actions,
  not proven solutions.
- Explicitly identify missing evidence.
- Never describe longer estimated delivery times as over-promising.
- Never conclude that the estimation model is conservative
  based only on the difference between two averages.
- Do not calculate or interpret the difference between average
  delivery times unless the metric populations are confirmed
  to be comparable.
- Do not infer that delivery estimates affect conversion
  without conversion data or an experiment.
- Describe the delivery-time comparison as a descriptive
  observation, not proof of model quality.

""",

        expected_output="""
A business analysis containing:

1. Executive Summary
2. Verified Findings
3. Operational Risks
4. Business Implications
5. Recommended Investigations and Actions
6. Data Limitations

Use BRL currency notation, preserve historical context,
and distinguish facts from hypotheses.
""",

        agent=agent
    )






from crewai import Task


def create_business_research_task(agent, context=None):
    return Task(
        description="""
        Research and interpret the following e-commerce business question.

        BUSINESS QUESTION:
        {question}

        VERIFIED ANALYTICS:
        {analytics_data}

        RETRIEVED KNOWLEDGE-BASE CONTEXT:
        {knowledge_context}

        Use the Data Analyst's report as additional context.

        RESPONSIBILITIES:
        1. Explain relevant business concepts and KPI definitions.
        2. Interpret supplied metrics using retrieved documentation.
        3. Identify possible operational explanations.
        4. Highlight data limitations.
        5. Distinguish documented facts from hypotheses.
        6. Identify additional data needed to validate hypotheses.

        STRICT RULES:
        - Never invent metrics or sources.
        - Do not treat correlation as causation.
        - Preserve metric definitions and populations.
        - Do not invent industry benchmarks.
        - Clearly identify unsupported explanations.

        OUTPUT FORMAT:
        1. Business Context
        2. Relevant Metric Definitions
        3. Evidence-Based Interpretation
        4. Possible Explanations
        5. Data Limitations
        6. Additional Data Required
        """,
        expected_output=(
            "A structured research report grounded in verified "
            "analytics and retrieved documentation."
        ),
        agent=agent,
        context=context or []
    )


def create_strategy_task(agent, context=None):
    return Task(
        description="""
        Develop practical business recommendations based on the
        following e-commerce analysis.

        BUSINESS QUESTION:
        {question}

        VERIFIED ANALYTICS:
        {analytics_data}

        KNOWLEDGE-BASE CONTEXT:
        {knowledge_context}

        PREVIOUS ANALYSIS:
        Review the outputs of the Data Analyst and Business Researcher
        provided through task context.

        RESPONSIBILITIES:

        1. Identify the most important business opportunities.
        2. Recommend practical actions supported by the evidence.
        3. Prioritize recommendations by potential business impact.
        4. Identify operational risks and implementation challenges.
        5. Explain what additional data is needed to validate
           recommendations.

        STRICT RULES:

        - Never invent metrics, financial projections, or benchmarks.
        - Never present hypotheses as established facts.
        - Do not claim causation from correlation.
        - Do not invent competitor comparisons.
        - Preserve the definitions and populations of metrics.
        - Every recommendation must connect to supplied evidence.
        - Clearly label recommendations that require further testing.
        - Never claim that delivery estimates underestimate actual
          delivery times based only on average delivery times.

        - Never interpret the difference between average estimated
          and actual delivery times as proof of estimation model quality.

        - Do not predict improvements in review scores or customer
          support volume without supporting evidence.

        - Do not claim statistical significance unless a statistical
          test has actually been performed.

        - Describe recommendations as proposed actions, not proven
          solutions.

        - Do not describe historical dataset results as current
          business performance.
        OUTPUT FORMAT:

        1. Strategic Assessment
        2. Key Business Opportunities
        3. Prioritized Recommendations
        4. Expected Business Impact (qualitative unless quantified data exists)
        5. Risks and Limitations
        6. Additional Data Required
        """,
        expected_output=(
            "An evidence-based strategic report containing prioritized "
            "recommendations, business rationale, risks, and data gaps."
        ),
        agent=agent,
        context=context or []
    )
