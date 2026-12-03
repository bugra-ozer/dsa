class Solution:
    def isLongPressedName(self, name: str, typed: str) -> bool:
        idx_n,idx_t=0,0
        if len(name)>len(typed): return False

        while (idx_t<=len(name)-1 and idx_n<=len(typed)-1):
            if typed[idx_n]==name[idx_t]:
                if idx_t==len(name)-1:
                    idx_n+=1
                    if idx_n<=len(typed)-1:
                        if not typed[idx_n]==name[idx_t]: return False
                else:
                    idx_n+=1
                    idx_t+=1
                    if not idx_n<=len(typed)-1: return False
            elif (typed[idx_n]==name[idx_t-1] and idx_n!=0 and idx_t!=0):
                idx_n+=1
                if not idx_n<=len(typed)-1: return False
            else:
                return False
        return True