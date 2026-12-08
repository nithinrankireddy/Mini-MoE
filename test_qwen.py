import urllib.request
import json

url = "http://127.0.0.1:8001/v1/chat/completions"

data = {
    "messages": [
        {
            "role": "user",
            "content": "Explain what a REST API is in one sentence."
        }
    ],
    "max_tokens": 100
}

request = urllib.request.Request(
    url,
    data=json.dumps(data).encode("utf-8"),
    headers={"Content-Type": "application/json"}
)

with urllib.request.urlopen(request) as response:
    result = json.loads(response.read().decode("utf-8"))

print(result["choices"][0]["message"]["content"])
