from serpapi import GoogleSearch

params = {
    "q": "Coffee",
    "engine": "google",
    "location": "Austin, Texas",
    "hl": "en",
    "gl": "us",
}

search = GoogleSearch(params)
results = search.get_dict()

print(results)
