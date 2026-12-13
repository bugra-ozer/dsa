from collections import Counter

class Solution:
    # Need Counter
    # Move it to result stack `t` and reduce it.
    # The moment character that alphabetically is top is matched, return `greedy`.
    def robotWithString(self, s: str) -> str:
        """"""
        stack=[]
        result=[]
        min_char='a'
        cnt=Counter(s)
        for ch in s:
            stack.append(ch)
            cnt[ch] -= 1

            while min_char != 'z' and cnt[min_char] == 0:
                min_char = chr(ord(min_char) + 1) # increment the minimum char (which is 'a' at first) as there is none.

            while stack and stack[-1] <= min_char:
                result.append(stack.pop())

        return "".join(result)
