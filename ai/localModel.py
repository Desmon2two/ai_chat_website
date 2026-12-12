import json
from urllib import error, parse, request

url = "http://localhost:11434/api/generate"
headers = {"Content-Type": "application/json"}
values = bytes(
    json.dumps(
        {
            "model": "granite4.2:3b",
            "prompt": "Hello!",
            "stream": False,
        }
    ),
    "ascii",
)
req = request.Request(url, headers=headers)
try:
    with request.urlopen(req, values) as response:

        respObject = json.loads(str(response.read(), "utf-8"))
        print(respObject["response"])
except error.URLError as e:
    print(e.code, e.reason, "\n", e.read())
