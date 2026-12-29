import requests

res = requests.get ("https://jsonplaceholder.typicode.com/users")
users = res.json()
print(len(users))
for user in users:
    print(user["name"])
