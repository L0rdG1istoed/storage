import requests

url = "https://jsonplaceholder.typicode.com/users

def f():
    resp = requests.get(url)
    users = resp.json()
    for user in users:
        name = user["name"]
        city = user["address"]["city"]
        phone = user["phone"]
        print(f"Имя: {name}, Город: {city}, Телефон: {phone}")
f()
