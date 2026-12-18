import json
from urllib import error, request


def askModel(prompt: str) -> str:
    url = "http://localhost:11434/api/generate"
    headers = {"Content-Type": "application/json"}
    values = bytes(
        json.dumps(
            {
                "model": "granite4.2:3b",
                "prompt": prompt,
                "stream": False,
            }
        ),
        "ascii",
    )
    req = request.Request(url, headers=headers)
    try:
        with request.urlopen(req, values) as response:
            respObject = json.loads(str(response.read(), "utf-8"))
            return respObject["response"]
    except error.URLError as e:
        raise (e.code, e.reason, "\n", e.read())
