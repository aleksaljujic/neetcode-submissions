class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        check_set = set()

        for i in range(len(board)):
            for j in range(len(board)):
                if board[i][j] in check_set:
                    return False
                if board[i][j].isnumeric():
                    check_set.add(board[i][j])
            check_set.clear()

        check_set.clear()
        for j in range(len(board)):
            for i in range(len(board)):
                if board[i][j] in check_set:
                    return False
                if board[i][j].isnumeric():
                    check_set.add(board[i][j])
            check_set.clear()

        check_set.clear()
        for i in range(3):
            for j in range(3):
                for k in range(3):
                    for p in range(3):
                        a = 3*i+k
                        b = 3*j+p
                        if board[a][b] in check_set:
                            return False
                        if board[a][b].isnumeric():
                            check_set.add(board[a][b])
                check_set.clear()

        return True

