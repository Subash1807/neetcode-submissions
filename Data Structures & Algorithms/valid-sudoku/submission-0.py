class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for r in range(9):
            rowSeen = set()
            for c in range(9):
                if board[r][c] == '.':
                    continue
                if board[r][c] in rowSeen:
                    return False               
                rowSeen.add(board[r][c])
        
        for c in range(9):
            colSeen = set()
            for r in range(9):
                if board[r][c] == '.':
                    continue
                if board[r][c] in colSeen:
                    return False
                colSeen.add(board[r][c])
        
        
        
        for box in range(9):
            squareSeen = set()
            start_row = (box // 3) * 3
            start_col = (box % 3) * 3
            for row in range(3):
                for col in range(3):
                    if board[start_row + row][start_col + col] == '.':
                        continue
                    if board[start_row + row][start_col + col] in squareSeen:
                        return False
                    squareSeen.add(board[start_row + row][start_col+col])

        return True
                

                