import json
with open('menu.json', encoding="utf-8") as file:
    data = json.load(file)
    total = {}
    for item in data:
        print(f"{item['name']}: {item['category']} - {item['price']}")
        total[item['name']] = item['price']
    print()
    for item in data:
        if item['category'] == 'Pizza':
            print(f"{item['name']} - {item['price']}")

max_menu = max(total, key=lambda x : total[x])
min_menu = min(total, key=lambda x : total[x])

print()
print(f"Eng arzon taom: {min_menu}\nEng qimmat taom: {max_menu}")