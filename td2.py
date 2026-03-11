import csv

with open('contacts.csv',newline='') as csvfile:
    spamreader = csv.reader(csvfile, delimiter= ';', quotechar='|')
    for row in spamreader:
        prenom = row[0]
        nom = row[1]
        tel = row[2]
        email = row[3]
        print(f'Prenom: {prenom} / Nom: {nom} / tel: {tel} / Email: {email}')