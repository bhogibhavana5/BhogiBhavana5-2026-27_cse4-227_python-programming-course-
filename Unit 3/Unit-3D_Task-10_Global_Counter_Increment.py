count = 0  # Global counter

def increment():
    global count
    count += 1
    print("Counter:", count)

increment()
increment()
increment()

print("Final Counter:", count)
