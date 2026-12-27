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

class Solution:
    def bucketSort(self, nums: list[int], k: int) -> list[int]:
        count = {}
        freq = [[] for i in range(len(nums) + 1)]

        for num in nums:
            count[num] = 1 + count.get(num, 0)
        for num, cnt in count.items():
            freq[cnt].append(num)

        res = []
        for i in range(len(freq) - 1, 0, -1):
            for num in freq[i]:
                res.append(num)
                if len(res) == k:
                    return res