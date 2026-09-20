def is_valid_sudoku_solution(matrix):
    required_digits = set(range(1, 10))
    
    for row in matrix:
        if set(row) != required_digits:
            return False
            
    for col_idx in range(9):
        column = [matrix[row_idx][col_idx] for row_idx in range(9)]
        
        if set(column) != required_digits:
            return False
            
    for box_row in range(0, 9, 3):
        for box_col in range(0, 9, 3):
            sub_box = []

            for i in range(3):
                for j in range(3):
                    sub_box.append(matrix[box_row + i][box_col + j])
            if set(sub_box) != required_digits:
                return False
                
    return True
