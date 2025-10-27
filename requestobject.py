import requests
from urllib3 import response

response = requests.get("https://api.restful-api.dev/objects")

print(response.status_code)   # 200
print(response.headers['content-type'])
print(response.json())  

