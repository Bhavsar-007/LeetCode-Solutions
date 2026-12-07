class Solution(object):
    def lengthOfLastWord(self, s):
        count = 0
        for i in range(len(s)-1,-1,-1):
            if s[i]==' ':
                continue
            elif s[i]!=' ' and s[i-1]==' ':
                count+=1
                return count 
            else:
                count+=1

        return count
        