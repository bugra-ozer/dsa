import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counter=Counter(nums)
        result = []
        heap = []
        for key, val in counter.items():
            heapq.heappush(heap, (val, key))
            while len(heap)>k: #check if top is less than current
                heapq.heappop(heap)

        for j in heap:
            result.append(j[1])
        return result