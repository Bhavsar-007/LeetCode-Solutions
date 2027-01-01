# The isBadVersion API is already defined for you.
# @param version, an integer
# @return a bool
# def isBadVersion(version):

class Solution(object):
    def firstBadVersion(self, n):
        
        for i in range(1,n+1):
            if isBadVersion(i) == True:
                return i