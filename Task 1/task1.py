def solve_sudoku(board):
    """
    Solves a Sudoku puzzle using backtracking algorithm.
    
    Args:
        board: 9x9 Sudoku board represented as a list of lists,
              with '.' representing empty cells
    
    Returns:
        True if a solution is found, False otherwise
    """
    # Find an empty cell
    empty_cell = find_empty(board)
    
    # If no empty cell is found, the puzzle is solved
    if not empty_cell:
        return True
    
    row, col = empty_cell
    
    # Try digits 1-9 for the empty cell
    for digit in range(1, 10):
        # Convert digit to string for consistency with board representation
        digit_str = str(digit)
        
        # Check if placing the digit is valid
        if is_valid(board, row, col, digit_str):
            # Place the digit
            board[row][col] = digit_str
            
            # Recursively try to solve the rest of the puzzle
            if solve_sudoku(board):
                return True
            
            # If placing the digit doesn't lead to a solution, backtrack
            board[row][col] = '.'
    
    # No valid digit found for this cell, need to backtrack
    return False

def find_empty(board):
    """
    Finds an empty cell in the board.
    
    Args:
        board: 9x9 Sudoku board
    
    Returns:
        (row, col) tuple of empty cell position, or None if no empty cell exists
    """
    for row in range(9):
        for col in range(9):
            if board[row][col] == '.':
                return (row, col)
    return None

def is_valid(board, row, col, digit):
    """
    Checks if placing digit at board[row][col] is valid according to Sudoku rules.
    
    Args:
        board: 9x9 Sudoku board
        row: Row index (0-8)
        col: Column index (0-8)
        digit: Digit to check ('1'-'9')
    
    Returns:
        True if placing the digit is valid, False otherwise
    """
    # Check row
    for i in range(9):
        if board[row][i] == digit:
            return False
    
    # Check column
    for i in range(9):
        if board[i][col] == digit:
            return False
    
    # Check 3x3 box
    box_row, box_col = 3 * (row // 3), 3 * (col // 3)
    for i in range(box_row, box_row + 3):
        for j in range(box_col, box_col + 3):
            if board[i][j] == digit:
                return False
    
    return True

def print_board(board):
    """
    Prints the Sudoku board in a readable format.
    
    Args:
        board: 9x9 Sudoku board
    """
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print('-' * 21)
        
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print('|', end=' ')
            
            if j == 8:
                print(board[i][j])
            else:
                print(board[i][j], end=' ')

# Example usage
def main():
    # Example Sudoku puzzle (. represents empty cells)
    board = [
        ['5', '3', '.', '.', '7', '.', '.', '.', '.'],
        ['6', '.', '.', '1', '9', '5', '.', '.', '.'],
        ['.', '9', '8', '.', '.', '.', '.', '6', '.'],
        ['8', '.', '.', '.', '6', '.', '.', '.', '3'],
        ['4', '.', '.', '8', '.', '3', '.', '.', '1'],
        ['7', '.', '.', '.', '2', '.', '.', '.', '6'],
        ['.', '6', '.', '.', '.', '.', '2', '8', '.'],
        ['.', '.', '.', '4', '1', '9', '.', '.', '5'],
        ['.', '.', '.', '.', '8', '.', '.', '7', '9']
    ]
    
    print("Sudoku Puzzle:")
    print_board(board)
    print("\nSolving...\n")
    
    if solve_sudoku(board):
        print("Sudoku Solution:")
        print_board(board)
    else:
        print("No solution exists for this Sudoku puzzle.")

if __name__ == "__main__":
    main()