from ..utils.prompt_loader import load_prompt

from ..tools.web_search import WebSearchTool
from ..container import ai_provider


class ResearchService:

    async def research(self, query: str) -> str:
        # print("\nResearch function called ....")

        # search (query)
        web_response = await WebSearchTool().search(query)
        # print("\nweb_response : ", web_response)
        
        # load sumary_prompt.md
        prompt_template = load_prompt("summary_prompt.md")

        # build prompt
        summary_prompt = (
            prompt_template
            .replace("__QUESTION__", query)
            .replace("__SEARCH_RESULTS__", 
                     "\n".join(
                        f"Title: {res['title']}\n"
                        f"Snippet: {res['body']}\n"
                        f"URL: {res['href']}"
                        for res in web_response
                    ) if web_response else "No search results found")
        )

        # call llm.generate()
        result = await ai_provider.generate(summary_prompt)
        # print("\n Result: ", result)

        # return summary
        return result