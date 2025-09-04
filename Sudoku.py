#Sudoku in codewars
def sudoku(board) -> None:
    def isValid(board, i, k, n):
        box_start = (i // 3) * 3
        box_finish = (k // 3) * 3
        for row in range(9):
            if board[i][row] == n: return False
            if board[row][k] == n: return False
            r = box_start + row // 3
            l = box_finish + row % 3
            if board[r][l] == n: return False
        return True
    def backdown():
        for i in range(9):
            for k in range(9):
                if board[i][k] == 0:
                    for d in range(1, 10):
                        if isValid(board, i, k, d):
                            board[i][k] = d
                            if backdown():
                                return True
                            board[i][k] = 0
                    return False
        return True
    backdown()
    return board
                        
        