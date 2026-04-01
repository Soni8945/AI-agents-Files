from serpapi import GoogleSearch
import json
import requests
import os
from dotenv import load_dotenv

load_dotenv()
HF_TOKEN = os.getenv("HF_TOKEN")


params = {
    "engine": "google",
    "q": "AI trends 2026",
    "location": "India",
    "api_key": "95e5ad809c761fe11ea6c0ec3d7fae716a6313dff5e47ecce24b84a65f9eee5f"
}

search = GoogleSearch(params)
results = search.get_dict()

print(json.dumps(results, indent=2))

context = json.dumps(results, indent=2)

query = "What are the top AI trends mentioned?"

API_URL = "https://api-inference.huggingface.co/models/mistralai/Mistral-7B-Instruct-v0.2"

headers = {
    "Authorization": f"Bearer {HF_TOKEN}"
}

payload = {
    "inputs": f"""Answer ONLY using the provided data.
    DATA:{context}
    QUESTION:{query}
    """
}

response = requests.post(API_URL, headers=headers, json=payload)

output = response.json()

print(output[0]["generated_text"])
