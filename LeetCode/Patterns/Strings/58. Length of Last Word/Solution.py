class Solution(object):
    def lengthOfLastWord(self, s):
        count = 0
        s1 = s.strip()
        str1 = s1[::-1]
        for ch in str1:
            if ch.isalpha() and ch != ' ':
                count +=1
            else:
                return count
        return count
        