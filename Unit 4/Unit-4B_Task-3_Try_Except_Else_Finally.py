try:
    text = input("Enter a number: ")
    num = int(text)

except ValueError:
    print("Error: Please enter a valid integer.")

else:
    print("Square:", num * num)

finally:
    print("Program finished")
