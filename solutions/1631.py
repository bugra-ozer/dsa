import heapq
class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        """Not the best solution."""
        heap=[]
        visited=set()
        off_sets=[(0, 1), (0, -1), (1, 0), (-1, 0)]
        rows, cols = len(heights), len(heights[0])
        heapq.heappush(heap, (0, 0, 0))
        while heap:
            effort, r, c = heapq.heappop(heap)
            if (r,c) in visited: continue # do not miss this if check as several parts can connect to same area which draws even more.
            visited.add((r,c))
            if r==rows-1 and c==cols-1:return effort # found last part
            else: # not result
                for dc, dr in off_sets:
                    new_r, new_c = r+dr, c+dc
                    if 0 <= new_r < rows and 0 <= new_c < cols:
                        # valid
                        diff=abs(heights[r][c]-heights[new_r][new_c])
                        new_effort=max(effort, diff)
                        if (new_r, new_c) not in visited: heapq.heappush(heap, (new_effort, new_r, new_c))

class Solution:
    def minimumEffortPath(self, heights: list[list[int]]) -> int:
        """Optimal."""
        heap=[]
        off_sets=[(0, 1), (0, -1), (1, 0), (-1, 0)]
        rows, cols = len(heights), len(heights[0])
        best_effort= {(r, c): float('inf') for r in range(rows) for c in range(cols)}
        best_effort[(0,0)]=0
        heapq.heappush(heap, (0, 0, 0))
        while heap:
            effort, r, c = heapq.heappop(heap)
            if effort>best_effort[(r,c)]: continue
            if r==rows-1 and c==cols-1:return effort # found last part
            else: # not result
                for dc, dr in off_sets:
                    new_r, new_c = r+dr, c+dc
                    if 0 <= new_r < rows and 0 <= new_c < cols:
                        # valid
                        diff=abs(heights[r][c]-heights[new_r][new_c])
                        new_effort=max(effort, diff)
                        if new_effort<best_effort[(new_r, new_c)]:
                            best_effort[(new_r, new_c)]=new_effort
                            heapq.heappush(heap, (new_effort, new_r, new_c))