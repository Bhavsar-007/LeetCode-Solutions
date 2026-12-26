class Solution(object):
    def checkPerfectNumber(self, num):
        if num <= 1:
            return False
        
        SUM = 1

        for i in range(2, int(num ** 0.5)+1):
            if num % i == 0:
                SUM += i

                if i!= num // i:
                    SUM += num // i
        return SUM == num
        