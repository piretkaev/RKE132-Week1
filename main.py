#kirjutage programm, mis küsib kasutajalt nime ja tervitab teda nimepidi

#Algus
#Küsi kasutajalt eesnimi
#Salvesta väärtus muutujasse first_name
#Väljastab tervitust: "Hello, <eesnimi>!"
#Lõpp


first_name = input("Enter your first name:")
print("Hello, " + first_name + "!")

#f-string
print(f"Hello, {first_name}!")

last_name = input("Enter you last name: ")
print(f"Hello, {first_name} {last_name}!")