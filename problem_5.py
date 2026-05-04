import json
with open('students.json', encoding="utf-8") as file:
    data = json.load(file)
    python_cours = []
    kurslar = {}
    for student in data:
        print(f"{student['name']}: {student['age']} - {student['courses']}")
        if 'Python' in student['courses']:
            python_cours.append(student['name'])
        for kurs in student['courses']:
            if kurs not in kurslar:
                kurslar[kurs] = 1
            else:
                kurslar[kurs] += 1

print()
print(f"Python kursi o'quvchilari: {", ".join(python_cours)}\n")
for key, val in kurslar.items():
    print(f"{key}: {val}")