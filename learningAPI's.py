import requests

response = requests.get('https://api.thedogapi.com/v1/images/search')
print(response.content)
data = response.json()
image_url = data[0]["url"]
image_response = requests.get(image_url)
with open("chart.png", mode="wb") as file:
	file.write(image_response.content)
print('Alex')