import requests
import json
import time
import datetime
import os
import shutil

today = datetime.date.today().isoformat()
try:
    shutil.rmtree(f"{today}")
except FileNotFoundError:
    pass
os.makedirs(f"{today}")

limitVar = 20 # size of page
maxAttempts = 15 # 20 * 15 = 300 maximum possible job entries under filters

url = "https://prosple-gw.global.ssl.fastly.net/internal"
sha256Hash = "1982304a7cdde98d33725518193183e5b5c7fd12d0033e1082e4ef9b51c66cb9"

for i in range(0, maxAttempts):
    offsetVar = i * limitVar
    # offset not being used
    variables = "{\"parameters\":{\"gid\":\"6\",\"range\":{\"offset\":" + str(offsetVar) + ",\"limit\":" + str(limitVar) + "},\"sortBy\":{\"criteria\":\"CLOSING_DATE\",\"direction\":\"ASC\"},\"workRightLocation\":\"29058\",\"selectedStartDateRangeFacet\":null,\"defaultBid\":0,\"experiments\":{\"sortByBidPopularityKeyword\":\"FIFTH_VARIATION\",\"prod2432\":false},\"selectedLocationFacets\":[{\"id\":\"9692\",\"childFacets\":[{\"id\":\"9699\",\"childFacets\":[]}]}],\"studyFieldsFilter\":\"502\"}}"
    extensions = "{\"persistedQuery\":{\"version\":1,\"sha256Hash\":\"" + sha256Hash + "\"}}"
    params = {
        "operationName": "OpportunitiesSearchWithoutStudyFieldFacets",
        "variables": variables,
        "extensions": extensions
    }
    data = requests.get(url, params=params)
    time.sleep(5)
    if data.status_code == 200:
        with open(f"{today}/{i}.json", "w") as jsonFile:
            json.dump(data.json(), jsonFile)
            print(f"API GET attempt {i}: {data.status_code} {data.reason}")
    else:
        raise Exception(f"Received status code: {data.status_code} {data.reason}")
