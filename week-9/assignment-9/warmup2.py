import requests

url = "https://api.agify.io/?name=michael"

response = requests.get(url)
data = response.json()

print("Name:", data["name"])
print("Predicted age:", data["age"])
print("Birthday:", data.get("birthday", "Not available"))