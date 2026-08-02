import requests

response = requests.post(
    url="http://127.0.0.1:80/api/flag",
    cookies={"session": "inside"}
)
print(response.text)
