from pprint import pprint
import csv
import re


# читаем адресную книгу в формате CSV в список contacts_list
with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

pprint(contacts_list)

# TODO 1: выполните пункты 1-3 ДЗ

corrected_contacts = [contacts_list[0]]

for contact in contacts_list[1:]:
    fio_string = ' '.join(contact[:3])
    fio_parts = fio_string.split()

    new_contact = contact.copy()
    if len(fio_parts) >= 1:
        new_contact[0] = fio_parts[0]
    if len(fio_parts) >= 2:
        new_contact[1] = fio_parts[1]
    if len(fio_parts) >= 3:
        new_contact[2] = fio_parts[2]
    corrected_contacts.append(new_contact)


pattern = (
    r"\+?(7|8)\s*\(?(\d{3})\)?\s*[-\s]*?(\d{3})[-\s]*?(\d{2})[-\s]*?(\d{2})\s*[\(]?([доб\.]+)?\s*(\d{4})?[\)]?"
)
subst = "+7(\\2)\\3-\\4-\\5 \\6\\7"

for contact in corrected_contacts[1:]:
    if len(contact) > 5 and contact[5]:
        contact[5] = re.sub(pattern, subst, contact[5], flags=re.MULTILINE).strip()

print(corrected_contacts)

address_book = [corrected_contacts[0]]
for contact in corrected_contacts[1:]:
    found_duplicate = False
    for existing_contact in address_book[1:]:
        if contact[0] == existing_contact[0] and contact[1] == existing_contact[1]:
            for i in range(len(contact)):
                if not existing_contact[i] and contact[i]:
                    existing_contact[i] = contact[i]
            found_duplicate = True
            break
    if not found_duplicate:
        address_book.append(contact)

# TODO 2: сохраните получившиеся данные в другой файл
# код для записи файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8") as f:
    datawriter = csv.writer(f, delimiter=',')
    # Вместо contacts_list подставьте свой список
    datawriter.writerows(address_book)