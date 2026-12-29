import requests

num = input("User number: ")
res = requests.get("https://jsonplaceholder.typicode.com/users/" + num)
print(res.status_code)
if res.status_code == 200:
    data = res.json()
    print(data["name"], data["address"]["city"])
else:
    print("User not found")