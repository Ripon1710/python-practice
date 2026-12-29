import requests

res = requests.get ("https://jsonplaceholder.typicode.com/users/1")
print(res.status_code)
data = res.json()
print(data)
print(data["name"])
print(data["email"])
print(data["address"]["city"])