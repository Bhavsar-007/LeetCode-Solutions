class Solution(object):
    def checkPerfectNumber(self, num):
        SUM = 0
        for i in range(1,num):
            if num % i == 0:
                SUM += i
        return SUM == num
        