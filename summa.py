import requests

url = "https://sih.gov.in/sih2025PS"

res = requests.get(url, 'html.parser')
print(res)