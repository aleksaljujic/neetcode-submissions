class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row_sets = [set() for _ in range(9)]
        col_sets = [set() for _ in range(9)] 
        area_sets = [set() for _ in range(9)]
        
        for i in range(9):
            for j in range(9):

                if board[i][j] in row_sets[i]:
                    return False
                if board[i][j].isnumeric():
                    row_sets[i].add(board[i][j])

                if board[i][j] in col_sets[j]:
                    return False
                if board[i][j].isnumeric():
                    col_sets[j].add(board[i][j])

                if board[i][j] in area_sets[3*(i//3)+j//3]:
                    return False
                if board[i][j].isnumeric():
                    area_sets[3*(i//3)+j//3].add(board[i][j])

        return True
