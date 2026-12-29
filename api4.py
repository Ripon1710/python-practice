import requests

new_user = {"name": "Ripon", "email": "ripon@example.com"}
res = requests.post ("https://jsonplaceholder.typicode.com/users", json=new_user)
print(res.status_code)
print(res.json())
