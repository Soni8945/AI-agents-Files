from pytrends.request import TrendReq
import time

pytrends = TrendReq(
    hl = 'en-US', # Language
    tz = 360
)

keywords = ["nike", "Bata", "puma"]
pytrends.build_payload(
    kw_list=keywords,
    cat=0,
    timeframe='today 12-m',
    geo='US',
    gprop=''
    )

time.sleep(10)


data = pytrends.interest_over_time()
# json_string = data.to_json()
# print(json_string)

print(data)