import asyncio
from fastmcp import Client

async def main():

    async with Client("serp_searchwithmcpserver.py") as client:

        tools = await client.list_tools()
        print("Tools:", tools)

        result = await client.call_tool(
            "search_product",
            {"query": "Nike Shoes"}
        )

        print("Result:", result)

if __name__ == "__main__":
    asyncio.run(main())