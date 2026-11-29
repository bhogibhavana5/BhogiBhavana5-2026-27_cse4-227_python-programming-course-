# Open the source file in read mode
source = open("sample.txt", "r")

# Read the content
content = source.read()

# Open the destination file in write mode
destination = open("copy.txt", "w")

# Write the content into copy.txt
destination.write(content)

# Close both files
source.close()
destination.close()

print("File copied successfully!")
