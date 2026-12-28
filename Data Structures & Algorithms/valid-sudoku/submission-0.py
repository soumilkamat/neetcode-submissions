class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = collections.defaultdict(set)
        columns = collections.defaultdict(set)
        squares = collections.defaultdict(set) # key is [r//3,c//3]

        for r in range(9):
            for c in range(9):
                if board[r][c]==".":
                    continue
                squares_key = (r//3, c//3)
                if (board[r][c] in rows[r] or
                    board[r][c] in columns[c] or 
                    board[r][c] in squares[squares_key]):
                    return False
                rows[r].add(board[r][c])
                columns[c].add(board[r][c])
                squares[squares_key].add(board[r][c])
        return True