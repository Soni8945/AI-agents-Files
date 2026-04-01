import requests
from fastmcp import FastMCP

mcp = FastMCP("serpapi-server")

@mcp.tool()
def search_product(query: str):
    """
    Search product using SerpAPI
    """

    url = "https://serpapi.com/search.json"

    params = {
        "q": query,
        "engine": "google",
        "product": "Nike Shoes",
        "api_key": "95e5ad809c761fe11ea6c0ec3d7fae716a6313dff5e47ecce24b84a65f9eee5f"   # 🔴 replace this
    }

    response = requests.get(url, params=params)
    data = response.json()

    # return only useful data
    results = []
    for item in data.get("organic_results", [])[:5]:
        results.append({
            "title": item.get("title"),
            "link": item.get("link"),
            "snippet": item.get("snippet")
        })

    return results


if __name__ == "__main__":
    mcp.run()