class Solution(object):
    def isPalindrome(self, s):
        s = s.lower()
        s_base = "".join([i for i in s if i.isalnum()])
        return s_base == s_base[::-1]