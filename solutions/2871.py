class Solution:
    def maxSubarrays(self, nums: list[int]) -> int:
        count_arr=0
        current_and=-1

        for i in range(len(nums)):
            current_and&=nums[i]
            if current_and==0:
                count_arr+=1
                current_and=-1

        if count_arr==0: return 1
        else: return count_arr
