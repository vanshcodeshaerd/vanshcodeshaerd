#!/usr/bin/env python3
"""Fetch the real GitHub contribution calendar via GraphQL and write data/contrib.json.
Runs in CI with the repo's GITHUB_TOKEN (public contribution data is readable with any token)."""
import json, os, urllib.request

TOKEN = os.environ["GH_TOKEN"]
LOGIN = os.environ.get("LOGIN", "vanshcodeshaerd")

QUERY = """
query($login:String!){
  user(login:$login){
    contributionsCollection{
      contributionCalendar{
        totalContributions
        weeks{ contributionDays{ date contributionLevel } }
      }
    }
  }
}"""

LEVELS = {"NONE":0,"FIRST_QUARTILE":1,"SECOND_QUARTILE":2,"THIRD_QUARTILE":3,"FOURTH_QUARTILE":4}

req = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({"query": QUERY, "variables": {"login": LOGIN}}).encode(),
    headers={"Authorization": "bearer " + TOKEN, "Content-Type": "application/json",
             "User-Agent": "contrib-grid"},
)
resp = json.load(urllib.request.urlopen(req))
cal = resp["data"]["user"]["contributionsCollection"]["contributionCalendar"]

weeks = [[{"date": d["date"], "level": LEVELS[d["contributionLevel"]]}
          for d in w["contributionDays"]] for w in cal["weeks"]]

os.makedirs("data", exist_ok=True)
json.dump({"total": cal["totalContributions"], "weeks": weeks}, open("data/contrib.json", "w"))
print(f"fetched {cal['totalContributions']} contributions across {len(weeks)} weeks")
