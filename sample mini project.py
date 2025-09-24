print("Welcome to OutPut Wedding Planner")

hindu_wedding = {
    "Pre-Wedding Photoshoot": 25000,

    "Engagement": 10000,

    "Ganesh Puja": 12000,

    "Mehendi": 10000,

    "Haldi": 20000,

    "Sangeet": 22000,

    "Wedding Day": 150000,

    "Reception": 200000,
}

christian_wedding = {
    "Pre-Wedding Photoshoot": 25000,

    "Betrothal Ceremony": 8000,

    "Bridal Shower": 6000,

    "Bachelor/Spinster Party": 15000,

    "Reception": 180000
}

muslim_wedding = {
    "Pre-Wedding Photoshoot": 25000,

    "Mehendi": 10000,

    "Haldi/Mayun": 12000,

    "Dholki Night": 15000,

    "Nikah Ceremony": 50000,

    "Rukhsati": 10000,

    "Walima (Reception)": 12000
}

print("\nSelect Your Wedding Type")

print("1. Hindu Wedding")

print("2. Christian Wedding")

print("3. Muslim Wedding")

choice = input("Enter your choice (1/2/3): ")

if choice == "1":

    selected = hindu_wedding.copy()

    name = "Hindu Wedding"

elif choice == "2":

    selected = christian_wedding.copy()

    name = "Christian Wedding"

elif choice == "3":

    selected = muslim_wedding.copy()

    name = "Muslim Wedding"

else:

    print("Invalid choice")

    exit()

print("\n", name, "Package Includes:")

for event, cost in selected.items():

    print(" -", event, ":", cost)

total = sum(selected.values())

print("\nTotal Estimated Cost:", total)

try:

    budget = int(input("Enter your budget: "))

except ValueError:

    print("Invalid input")

    exit()

while budget < total and len(selected) > 0:

    print("\nYour budget is less than total cost")

    print("Remove any event to reduce cost")

    for i, (event, cost) in enumerate(selected.items(), 1):

        print(i, ".", event, "-", cost)

    try:

        remove_index = int(input("Enter the number to remove: "))

        if 1 <= remove_index <= len(selected):

            event_to_remove = list(selected.keys())[remove_index - 1]

            selected.pop(event_to_remove)

            total = sum(selected.values())

            print("Removed:", event_to_remove)

            print("New Total:", total)

        else:

            print("Invalid number")

    except ValueError:

        print("Enter a valid number")

if len(selected) == 0:

    print("All events removed. Contact us for custom plan")

    exit()

if budget >= total:

    print("\nYour plan is within budget")

    print("Remaining Balance:", budget - total)

    contact = input("Enter your contact number: ")

    if not contact.isdigit() or len(contact) < 10:

        print("Invalid contact number")

        exit()

    print("\nFinal Event Plan:")

    for event, cost in selected.items():

        print(" -", event, ":", cost)

    print("Final Total:", total)

    print("Thank you. We will contact you at", contact)

    print("While the meeting we can discuss about Event")

    print("We have HoneyMoon package also")

else:

    print("Sorry, your budget is still not enough")