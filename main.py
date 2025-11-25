from config.llm import get_llm
from crew.crew_setup import build_research_crew

if __name__ == "__main__":
    topic = "red fort blast and terror activities neutralized in the same time frame"
    
    llm = get_llm()
    crew = build_research_crew(llm, topic)
    
    result = crew.kickoff()
    
    print("\n===== FINAL REPORT =====")
    print(result)
