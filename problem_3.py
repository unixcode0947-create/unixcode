import json
with open('tickets.json', encoding="utf-8") as file:
    data = json.load(file)
    reys = {}
    total_seats = 0
    for pess in data:
        total_seats += pess['seats']
        if pess['from'] == "Tashkent":
            print(f"{pess['flight']} - {pess['to']} - {pess['price']}")
            reys[pess['flight']] = pess['price']

max_price = max(reys, key=lambda x : reys[x])
min_price = min(reys, key=lambda x : reys[x])

print()
print(f"Umumiy mavjud o'rinlar: {total_seats}\n")
print(f"Eng qimmat reys: {max_price}\nEng arzon reys: {min_price}")
import json
with open('tickets.json', encoding="utf-8") as file:
    data = json.load(file)
    reys = {}
    total_seats = 0
    for pess in data:
        total_seats += pess['seats']
        if pess['from'] == "Tashkent":
            print(f"{pess['flight']} - {pess['to']} - {pess['price']}")
            reys[pess['flight']] = pess['price']

max_price = max(reys, key=lambda x : reys[x])
min_price = min(reys, key=lambda x : reys[x])

print()
print(f"Umumiy mavjud o'rinlar: {total_seats}\n")
print(f"Eng qimmat reys: {max_price}\nEng arzon reys: {min_price}")