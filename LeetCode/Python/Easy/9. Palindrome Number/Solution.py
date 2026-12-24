class Solution(object):
    def isPalindrome(self, x):

        S = str(x)

        return S == S[::-1]     