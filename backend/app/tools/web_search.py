from ddgs import DDGS

class WebSearchTool:

    async def search(self, query:str, max_results:int = 5):
        # print("query_received : ", query)
        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=max_results))
                return results
                
        except Exception as e:
            print(type(e).__name__)
            return [e]
