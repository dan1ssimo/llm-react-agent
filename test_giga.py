import requests
import os
from pprint import pprint
url = "https://gigachat.devices.sberbank.ru/api/v1/models"

payload={}
headers = {
  'Accept': 'application/json',
  'Authorization': f'Bearer {os.getenv("GIGACHAT_ACCESS_TOKEN")}'
}

response = requests.request("GET", url, headers=headers, data=payload)

pprint(response.json())