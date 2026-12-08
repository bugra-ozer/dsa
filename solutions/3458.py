class Solution:
    def maxSubstringLength(self, s: str, k: int) -> bool:
        self.defaultFalseChecks(s,k)
        first, last = {}, {}
        for idx, val in enumerate(s):
            # build dictionaries:
            # first is, first appearance of a letter,
            # last is, last appearance of a letter.
            first.setdefault(val, idx)
            last[val]=idx

        # for loop each unique letter in first
            # while loop to check for validity as slice can move mid-loop
        intervals=[]
        for ch in first:
            start, end = first[ch], last[ch]
            curr=start # moving version of the start (as start fixed)
            while curr<=end:
                if first[s[curr]]<start:
                    break
                elif last[s[curr]]>end: # don't break as you can stretch it.
                    end=last[s[curr]]
                curr+=1
            else:
                if end-start<len(s)-1: # it is not the entire string
                    intervals.append((start, end))

        prev_end=-1
        count=0
        intervals=sorted(intervals, key=lambda x: x[1])
        for start, end in intervals:
            if start>prev_end:
                count+=1
            prev_end=end
        return count>=k


    def defaultFalseChecks(self, s, k):
        if s=="" or len(s)==1: return False
        elif k==0 and len(s)>0: return True