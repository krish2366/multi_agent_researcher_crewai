from crewai import Crew
from agents.reseacher import build_researcher
from agents.summarizer import build_summarizer
from agents.reporter import build_reporter

from tasks.research_task import build_research_task
from tasks.summarize_task import build_summarize_task
from tasks.report_task import build_report_task



def build_research_crew(llm, topic,emit):
    researcher = build_researcher(llm)
    summarizer = build_summarizer(llm)
    reporter = build_reporter(llm)

    t1 = build_research_task(researcher, topic,emit)
    t2 = build_summarize_task(summarizer,emit)
    t3 = build_report_task(reporter,emit)

    crew = Crew(
        agents=[researcher, summarizer, reporter],
        tasks=[t1, t2, t3],
        verbose=True
    )

    return crew
