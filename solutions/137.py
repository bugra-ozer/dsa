class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        """
        Runtime is linear,
        Memory also simplifies to linear even though it is len(unique items in num)
        """

        hashmap={}
        res=set()
        for i in range(len(nums)):
            hashmap.setdefault(nums[i], 0)
            if hashmap[nums[i]]==-1: # flagged
                continue
            elif hashmap[nums[i]]>=1: # will be 3 count
                hashmap[nums[i]]=-1
                res.discard(nums[i])
            else:
                hashmap[nums[i]]+=1
                res.add(nums[i])
        return res.pop()

    def singleNumber(self, nums: list[int]) -> int:
        """
        Solution wants bitwise manipulation, sourcing from any number appearing 3 times gives out `10` on bitwise ops.
        """
        res = 0

        for i in range(32):
            bit_sum = 0
            for num in nums:
                # this is the check most right bits of ALL the nums
                # Say [2,2,3,2]
                # 2 = 10, 2 = 10, 3 = 11, 2 = 10
                # Column 0 (right): 0 + 0 + 1 + 0 = 1 → 1 % 3 = 1
                # Column 1 (left): 1 + 1 + 1 + 1 = 4 → 4 % 3 = 1
                # What happened?
                # The final result (col0 + col1)=`11` in binary which is 3.
                # Because twos (and all number which appear 3 times) canceled each other out
                #
                # Read: chops off the i rightmost bits of num so & 1 can grab column i.
                # CHECK asset for detailed exp
                bit_sum += (num >> i) & 1

            if bit_sum % 3:
                # |= is bitwise `OR` ops

                # what happens here?
                # it is a write ops: pushes a 1 left into column i to build res back up bit by bit.
                res |= (1 << i)

        # Convert back to signed 32-bit if the sign bit (31) is set
        if res >= (1 << 31):
            res -= (1 << 32)

        return res