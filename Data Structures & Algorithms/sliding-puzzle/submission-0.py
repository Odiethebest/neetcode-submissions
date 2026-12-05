class Solution:
    def slidingPuzzle(self, board: List[List[int]]) -> int:
        from collections import deque

        start = tuple(x for row in board for x in row)
        queue = deque([(start, 0)])
        seen = {start}
        adj = [[1, 3], [0, 2, 4], [1,5], [0,4], [1,3,5],[2,4]]
        while queue:
            state, moves = queue.popleft()
            if state == (1, 2, 3, 4, 5, 0):
                return moves
            zero = state.index(0)
            for j in adj[zero]:
                nxt = list(state)
                nxt[zero], nxt[j] = nxt[j], nxt[zero]
                nxt = tuple(nxt)
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append((nxt, moves + 1))
        return -1