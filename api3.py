import requests

res = requests.get ("https://jsonplaceholder.typicode.com/users/999")
print(res.status_code)
print(res.json())