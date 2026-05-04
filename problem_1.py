import json

with open('orders.json', encoding="utf-8") as file:
    users = json.load(file)
    result = {}
    for user in users:
        name = user['customer_name']
        total = 0
        for i in user['items']:
            total += i['price'] * i['quantity']
        result[name] = total

temp = max(result, key=lambda x : result[x])
print(temp)
import json

with open('orders.json', encoding="utf-8") as file:
    users = json.load(file)
    result = {}
    for user in users:
        name = user['customer_name']
        total = 0
        for i in user['items']:
            total += i['price'] * i['quantity']
        result[name] = total

temp = max(result, key=lambda x : result[x])
print(temp)