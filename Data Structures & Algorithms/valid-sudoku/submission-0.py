class Solution:

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        m, n = len(board), len(board[0])
        # validate rows
        for i in range(m):
            seen = set()
            for c in board[i]:
                if c == ".":
                    continue
                if c in seen:
                    return False
                seen.add(c)
        
        # validate cols
        for j in range(n):
            seen = set()
            for i in range(m):
                if board[i][j] == ".":
                    continue
                if board[i][j] in seen:
                    return False
                seen.add(board[i][j])
        
        # validate cells
        rows = range(1, m, 3)
        cols = range(1, n, 3)
        directions = [
            (0, 0),
            (-1, -1),  # top-left
            (0, -1),   # up
            (1, -1),   # top-right
            (1, 0),    # right
            (1, 1),    # bottom-right
            (0, 1),    # down
            (-1, 1),   # bottom-left
            (-1, 0)    # left
        ]
        for i in rows:
            for j in cols:
                seen = set()
                for di, dj in directions:
                    ni, nj = i+di, j+dj
                    if 0<=ni<m and 0<=nj<n:
                        if board[ni][nj] == ".":
                            continue
                        if board[ni][nj] in seen:
                            return False
                        seen.add(board[ni][nj])
        return True
            
