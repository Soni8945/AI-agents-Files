from serpapi import GoogleSearch
import pandas as pd
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()
# hf = os.getenv("SERP_API_KEY")
hf="95e5ad809c761fe11ea6c0ec3d7fae716a6313dff5e47ecce24b84a65f9eee5f"
print(len(hf))

kw_list = ["nike shoes", "Bata shoes", "puma shoes"]
data = []

for keyword in kw_list:
    params = {
        "q" : keyword,
        "engine" : "google",
        "location" : "Austin, Texas",
        "hl" :"en",
        "gl": "us",
        "num": 5,
        "api_key": hf
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    organic = results.get("organic_results", [])
    # print(f"\nResults for: {keyword}\n")
    print(results)

    for r in organic[:5]:
        data.append({
            "Keyword": keyword,
            "Title": r.get("title"),
            "Link": r.get("link"),
            "Snippet": r.get("snippet")
        })
print(data)

# df = pd.DataFrame(data) 
# st.title("Google Search Results")
# st.dataframe(df)
