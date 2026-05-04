import json
with open('weather.json', encoding="utf-8") as file:
    data = json.load(file)
    city = {}
    for day in data:
        print(f"{day['city']}: {day['date']} - {day['temperature']} - {day['humidity']}")
        city[day['city']] = day['temperature']

total_day = sum(city.values())
max_day = max(city, key=lambda x : city[x])
min_day = min(city, key=lambda x : city[x])

print()
print(f"Eng issiq shahar: {max_day}\nEng sovuq shahar: {min_day}\n")
print(f"o'rtacha harorat: {total_day/len(city)}")