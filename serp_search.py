import trends
import json
import serpapi
from serpapi import GoogleSearch
import json

sch = serpapi.search(q="Coffe", engine="google", location= "Austin, Texas", hl="en", gl="us")
print(sch)

# result_obj = trends.search({"q"="Coffe", engine="google", location= "Austin, Texas", hl="en", gl="us"})
# json_string = str(result_obj)

# ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[0-?]*[ -/]*[@-~])')

# print(sch)



# # Replace with your actual SerpApi API key
# API_KEY = "YOUR_SERPAPI_KEY"

# params = {
#     "engine": "google",
#     "q": "Coffee",
#     "location": "Austin, Texas, United States",
#     "hl": "en",
#     "gl": "us",
#     "api_key": API_KEY
# }

# # Perform search
# search = GoogleSearch(params)

# # Get results as Python dictionary
# results = search.get_dict()

# # Convert to JSON string
# json_string = json.dumps(results, indent=4)

# # Print results
# print(json_string)