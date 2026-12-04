class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        q = deque([])
        visited = set()

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    q.append((i, j, 0))

        while q:

            i, j, d = q.popleft()

            visited.add((i, j))

            for di, dj in directions:
                ni, nj = i+di, j+dj

                if 0 <= ni < len(grid) and 0 <= nj < len(grid[0]) and grid[ni][nj] == 2**31 -1 and not (ni, nj) in visited:
                    grid[ni][nj] = d+1
                    q.append((ni, nj, d+1))
            


        