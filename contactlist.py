contact_list = [("John Doe","123-456-7890"), ("Jane Smith", "987-654-3210"),
("Alice Johnson", "555-123-4567")]
contact_list.append(("Will Smith", "122-111-2312"))
contact_list.append(("Bob Brown", "333-444-5555"))

names = [name for name, _ in contact_list]
formatted_contacts=[f"{name}: {phone}" for name, phone in contact_list]

print("Saved contacts: ", names)
print("\n")

print("Formatted contacts: ", formatted_contacts)
print("\nfull contact list:")

for name , phone in contact_list:
    print(f"{name}: {phone}")