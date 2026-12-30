class Solution(object):
    def kthDistinct(self, arr, k):
        freq={}

        for st in arr:
            freq[st] = freq.get(st,0)+1
        
        for i in arr:
            if freq[i] ==1:
                k-=1
                if k == 0:
                    return i
        return ""