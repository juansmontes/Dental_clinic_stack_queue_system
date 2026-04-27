
from datetime import datetime

clients = []

# =========================
# FUNCTION TO CALCULATE COST
# =========================
def calculate_value(client_type, service_type, quantity):

    client_type = client_type.strip().lower()
    service_type = service_type.strip().lower()

    if client_type == "particular":
        base_fee = 80000
    elif client_type == "eps":
        base_fee = 5000
    elif client_type == "prepaid":
        base_fee = 30000
    else:
        print("Invalid client type")
        return 0

    service_value = 0

    if client_type == "particular":
        if service_type == "cleaning":
            service_value = 60000
        elif service_type == "filling":
            service_value = 80000
        elif service_type == "extraction":
            service_value = 100000
        elif service_type == "diagnosis":
            service_value = 50000

    elif client_type == "eps":
        if service_type == "cleaning":
            service_value = 0
        elif service_type == "filling":
            service_value = 40000
        elif service_type == "extraction":
            service_value = 40000
        elif service_type == "diagnosis":
            service_value = 0

    elif client_type == "prepaid":
        if service_type == "cleaning":
            service_value = 0
        elif service_type == "filling":
            service_value = 10000
        elif service_type == "extraction":
            service_value = 10000
        elif service_type == "diagnosis":
            service_value = 0

    total = base_fee + (service_value * quantity)
    return total


# =========================
# INPUT CLIENTS
# =========================
num_clients = int(input("Enter number of clients: "))

for i in range(num_clients):
    print("\nClient", i + 1)

    id_number = input("ID: ")
    name = input("Name: ")
    phone = input("Phone: ")

    print("Client types: particular / eps / prepaid")
    client_type = input("Client type: ").lower()

    print("Services: cleaning / filling / extraction / diagnosis")
    service_type = input("Service type: ").lower()

    priority = input("Priority (urgent / normal): ").lower()
    if priority not in ["urgent", "normal"]:
        print("Invalid priority, defaulting to normal")
        priority = "normal"

    # VALIDATE DATE
    while True:
        try:
            date_input = input("Appointment date (YYYY-MM-DD): ")
            date = datetime.strptime(date_input, "%Y-%m-%d")
            break
        except:
            print("Invalid date format. Use YYYY-MM-DD")

    if service_type in ["cleaning", "diagnosis"]:
        quantity = 1
    else:
        quantity = int(input("Quantity: "))
        if quantity <= 0:
            print("Invalid quantity, setting to 1")
            quantity = 1

    total_payment = calculate_value(client_type, service_type, quantity)

    print("Total to pay:", total_payment)

    client = {
        "id": id_number,
        "name": name,
        "phone": phone,
        "client_type": client_type,
        "service_type": service_type,
        "priority": priority,
        "date": date,
        "quantity": quantity,
        "total": total_payment
    }

    clients.append(client)


# =========================
# STACK (URGENT EXTRACTIONS)
# =========================
stack = []

for c in clients:
    if c["service_type"] == "extraction" and c["priority"] == "urgent":
        stack.append(c)

# sort by closest date
stack.sort(key=lambda x: x["date"])

print("\n--- URGENT EXTRACTION STACK ---")
for c in stack:
    print(c["date"].date(), "-", c["name"], "-", c["id"])


# =========================
# QUEUE (NORMAL ATTENTION)
# =========================
queue = []

for c in clients:
    if not (c["service_type"] == "extraction" and c["priority"] == "urgent"):
        queue.append(c)

print("\n--- DAILY ATTENTION QUEUE ---")
for c in queue:
    print(c["name"], "-", c["service_type"])


# =========================
# RESULTS
# =========================
total_income = sum(c["total"] for c in clients)
extraction_count = sum(1 for c in clients if c["service_type"] == "extraction")

print("\n--- RESULTS ---")
print("Total clients:", len(clients))
print("Total income:", total_income)
print("Extraction patients:", extraction_count)


# =========================
# SEARCH CLIENT
# =========================
search_id = input("\nEnter ID to search: ")

found = False

for c in clients:
    if c["id"] == search_id:
        print("\nClient found:")
        print("Name:", c["name"])
        print("ID:", c["id"])
        print("Phone:", c["phone"])
        print("Client type:", c["client_type"])
        print("Service:", c["service_type"])
        print("Priority:", c["priority"])
        print("Date:", c["date"].date())
        print("Quantity:", c["quantity"])
        print("Total:", c["total"])
        found = True
        break

if not found:
    print("Client not found")
