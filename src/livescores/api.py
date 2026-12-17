from urllib3 import request
import requests

# Use example url for inital test of espn API coming from:
# https://publicapis.io/espn-sports-api
url = "https://site.api.espn.com/apis/site/v2/sports/football/nfl/scoreboard"

response = requests.get(url)
print(response.status_code)

data = response.json()

print(data)
