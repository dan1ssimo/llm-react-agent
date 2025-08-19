import requests
import os

url = "https://ngw.devices.sberbank.ru:9443/api/v2/oauth"

payload={
  'scope': 'GIGACHAT_API_PERS'
}
headers = {
  'Content-Type': 'application/x-www-form-urlencoded',
  'Accept': 'application/json',
  'RqUID': 'c10640c8-d25e-49b4-9dc4-1f31fe72e22c',
  'Authorization': f'Basic {os.getenv("GIGACHAT_AUTH_KEY")}'
}

response = requests.request("POST", url, headers=headers, data=payload)

print(response.text)