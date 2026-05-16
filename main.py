# Dictionary of people with tuples (Surname, Age, Address)
people = {
    "Emperor": ("Marshal", 10, "Summit Hills, Faith Avenue, Calabar"),
    "Agbe": ("Marshal", 10, "Summit Hills, Faith Avenue, Calabar"),
    "Chinedu": ("Okafor", 12, "No. 5 Unity Street, Enugu"),
    "Amina": ("Bello", 9, "Kano Road, Sabon Gari, Kano"),
    "Tunde": ("Adeyemi", 11, "Broad Street, Marina, Lagos"),
    "Ngozi": ("Eze", 13, "Garden Avenue, GRA, Enugu"),
    "Yakubu": ("Mohammed", 10, "Ahmadu Bello Way, Kaduna"),
    "Blessing": ("Udo", 8, "Etta Agbor Road, Calabar"),
    "Samuel": ("Johnson", 14, "Opebi Road, Ikeja, Lagos"),
    "Fatima": ("Aliyu", 12, "Sokoto Central Market Area, Sokoto"),
    "Ifeanyi": ("Nwosu", 9, "Awka Road, Onitsha, Anambra"),
    "Joy": ("Okon", 11, "Ikot Ekpene Road, Uyo, Akwa Ibom"),
    "Michael": ("Olawale", 13, "Ring Road, Ibadan, Oyo")
}

# Program to find value by key
key = input("Enter the first name: ")
if key in people:
    surname, age, address = people[key]
    print(f"Surname: {surname}, Age: {age}, Address: {address}")
else:
    print("Name not found.")
