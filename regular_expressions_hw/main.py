import csv
import re

# читаем файл
with open("phonebook_raw.csv", encoding="utf-8") as f:
    reader = csv.reader(f)
    contacts = list(reader)

# 1. Приводим ФИО в порядок
for contact in contacts[1:]:
    full_name = " ".join(contact[0:3]).split()

    if len(full_name) == 3:
        contact[0] = full_name[0]
        contact[1] = full_name[1]
        contact[2] = full_name[2]
    elif len(full_name) == 2:
        contact[0] = full_name[0]
        contact[1] = full_name[1]
        contact[2] = ""
    elif len(full_name) == 1:
        contact[0] = full_name[0]
        contact[1] = ""
        contact[2] = ""

# 2. Приводим телефоны к формату
pattern = r"(\+7|8)?\s*\(?(\d{3})\)?[\s-]?(\d{3})[\s-]?(\d{2})[\s-]?(\d{2})( доб\.?(\d+))?"

for contact in contacts[1:]:
    phone = contact[5]
    result = re.search(pattern, phone)

    if result:
        new_phone = "+7(" + result.group(2) + ")" + result.group(3) + "-" + result.group(4) + "-" + result.group(5)

        if result.group(7):
            new_phone += " доб." + result.group(7)

        contact[5] = new_phone

# 3. Убираем дубли (по фамилии и имени)
new_list = []
new_list.append(contacts[0])  # заголовки

for contact in contacts[1:]:
    found = False

    for saved in new_list:
        if contact[0] == saved[0] and contact[1] == saved[1]:
            found = True
            for i in range(len(contact)):
                if saved[i] == "" and contact[i] != "":
                    saved[i] = contact[i]

    if not found:
        new_list.append(contact)

# сохраняем новый файл
with open("phonebook.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(new_list)

print("Готово!")