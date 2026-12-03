class Solution:
    def findMaxLength(self, nums: list[int]) -> int:
        hashmap = {0: -1}

        balance = 0
        max_sequence = 0
        length = 0

        for idx in range(len(nums)):
            if nums[idx] == 0:
                balance -= 1
            elif nums[idx] == 1:
                balance += 1

            if balance not in hashmap:
                hashmap[balance] = idx
            else:  # we saw the balance
                length = idx - hashmap[balance]
            if length > max_sequence: max_sequence = length

        return max_sequence