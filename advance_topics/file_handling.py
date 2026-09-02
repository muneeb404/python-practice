
# WRITING/CREATING FILES IN PYTHON

lines = ["This is line 111111111\n", "This is line 2111111\n", "This is line 3111111\n"]
# open("filename", "mode of opening(read mode by default)")
fileData = open("demo_file.txt", "w")
text = fileData.writelines(lines)  # writes the list of strings to the file
print("Is Closed?", fileData.closed)
fileData.close()
print("Is Closed?", fileData.closed)




# READING FILES IN PYTHON

fileData = open("demo_file.txt", "r")
textread = fileData.read()  # reads the content of the file
print(textread)  # prints the content of the file
fileData.close()


# Handling Exceptions When Closing a File

try:
    file = open("demo_file.txt", "r")
    content = file.read()
    print(content)
except FileNotFoundError as e:
    print("Error:", e)
finally:
    file.close()
