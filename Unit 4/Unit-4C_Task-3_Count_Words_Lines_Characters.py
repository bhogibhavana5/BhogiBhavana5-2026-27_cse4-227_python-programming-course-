# Open the file in read mode
file = open("sample.txt", "r")

# Read the content
content = file.read()

# Count lines, words and characters
lines = content.splitlines()
words = content.split()
characters = len(content)

# Display the results
print("Number of lines:", len(lines))
print("Number of words:", len(words))
print("Number of characters:", characters)

# Close the file
file.close()
