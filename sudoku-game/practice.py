def compareValues(matrix, solvedMatrix, row, column, number):
  if(matrix[row][column] != 0):
    print("\nThe position you selected is not empty or 0. \nPlease select another position.")
    return
  else: 
    print("\nYou selected the correct position")

  if (number == solvedMatrix[row][column]):
    print(f"\nCongrats! You choose the correct number: {solvedMatrix[row][column]}.")
    matrix[row][column] = number 

    print("\nThe updated matrix is: \n")
    displayUnsolvedMatrix(matrix)
  else:
    print("\nBut, Your number is not correct. Try Again!\n")


def displayUnsolvedMatrix(matrix):
  for row in matrix:
    print(*row)


def checkValidInput(inputText, minValue = 0, maxValue = 8):
  while True:
    userValue = int(input(inputText))
    try:
      if(minValue <= userValue <= maxValue):
        return userValue
      print("Invalid input! Please add a valid input between 0 to 9 number")
    except ValueError: ("Invalid input!")

def main():
  matrix = [[8,0,6,0,0,3,0,9,0],
            [0,4,0,0,1,0,0,6,8],
            [2,0,0,8,7,0,0,0,5],
            [1,0,8,0,0,5,0,2,0],
            [0,3,0,1,0,0,0,5,0],
            [7,0,5,0,3,0,9,0,0],
            [0,2,1,0,0,7,0,4,0],
            [6,0,0,0,2,0,8,0,0],
            [0,8,7,6,0,4,0,0,3]] 
  # in this matrix[0][1] value is 0
  
  solvedMatrix = [[8,7,6,5,4,3,1,9,2],
                  [5,4,3,2,1,9,7,6,8],
                  [2,1,9,8,7,6,4,3,5],
                  [1,9,8,7,6,5,3,2,4],
                  [4,3,2,1,9,8,6,5,7],
                  [7,6,5,4,3,2,9,8,1],
                  [3,2,1,9,8,7,5,4,6],
                  [6,5,4,3,2,1,8,7,9],
                  [9,8,7,6,5,4,2,1,3]]

  displayUnsolvedMatrix(matrix)

  while True:
    user_row = checkValidInput("\nRow (0-8): ")
    user_column = checkValidInput("\nColumn (0-8): ")
    user_number = checkValidInput("\nNumber (0-8): ")

    print(f"\nYou selected the row-{user_row}, column-{user_column} \nand the number you selected is {user_number}")

    compareValues(matrix, solvedMatrix, user_row, user_column, user_number)

main()