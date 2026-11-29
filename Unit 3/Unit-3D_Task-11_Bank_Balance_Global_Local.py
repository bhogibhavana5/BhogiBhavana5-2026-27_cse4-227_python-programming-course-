balance = 5000  # Global balance

def deposit(amount):
    global balance
    balance += amount
    print("Deposited Amount:", amount)
    print("Updated Balance:", balance)

def show_local_balance():
    balance = 2000  # Local variable
    print("Local Balance:", balance)

# Function calls
deposit(1000)
show_local_balance()

print("Actual Bank Balance:", balance)
