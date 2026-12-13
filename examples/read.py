import json
from urllib.request import urlopen

url = "https://api.fountly.dev/v1/public/streams/02152d5783dd44beac70a4d951be7e37/facts?heading=*"
with urlopen(url, timeout=20) as response:
    stream = json.load(response)

for heading in stream["headings"]:
    for fact in heading["facts"]:
        print(
            fact["statement"],
            fact.get("writer_source_url"),
            fact["fountly_url"],
            sep="\n",
        )
