import time

class Solution:
    def twoSum(self, nums, target):
        clock=time.perf_counter()

        for i in range(len(nums)):
            for x in range(len(nums)):
                if i!=x:
                    if nums[i]+nums[x]==target:
                        cost=time.perf_counter()-clock
                        print(f"COST: {cost:.10f}")
                        return [i,x]
        return []

    def twoSumAlt(self, nums, target):
        clock=time.perf_counter()

        dicti={}
        for i in range(len(nums)):
            need=target-nums[i]
            if need in dicti:
                cost = time.perf_counter() - clock
                print(f"COST: {cost:.10f}")
                return [dicti[need], i]
            dicti[nums[i]]=i
        return []

if __name__ == "__main__":
    sol=Solution()
