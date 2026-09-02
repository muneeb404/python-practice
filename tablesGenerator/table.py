
# Write a program to generate multiplication tables from 2 to 20 and write it to the different
# files. Place these files in a folder for a 13-year-old.

def generateTable(num):
    tableContent = ""
    for i in range(1, 11):
        tableContent += f"{num} x {i} = {num*i}\n"

    with open(f"tablesGenerator/tables/table_{num}.txt", "w") as f:
        f.write(tableContent)

for i in range(2, 21):
    generateTable(i)
    