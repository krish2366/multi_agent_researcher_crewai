from ddgs import DDGS 
from crewai.tools import BaseTool

class WebSearchTool(BaseTool):
    name: str = "web_search"
    description: str = "Search the web using DuckDuckGo and return top results."

    def _run(self, query: str):
        try:
            with DDGS() as d:
                result = d.text(query,max_results=4)
                return result 
        except Exception as e:
            return {"error" : str(e)}