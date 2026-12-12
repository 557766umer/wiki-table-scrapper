def sumofnumbers(n):
    total = 0
    for i in range(1, n+1):
        total += i
    return total


print(sumofnumbers(5))

def contactlist():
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


print(contactlist())

def tables(n):
    for i in range(1, 11):
        print(f"{n} x {i} = {n*i}")


print(tables(5))


def arguments(n, *args, **kwargs):
    print("Positional argument:", n)
    print("Additional positional arguments:", args)
    print("Keyword arguments:", kwargs)
print(arguments(10, 20, 30, name="John", age=25))