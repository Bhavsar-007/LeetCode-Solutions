class Solution(object):
    def checkPerfectNumber(self, num):
        primes = [2,3,5,7,13]
        for p in primes:
            if ((2**p) - 1) * (2)**(p-1) == num:
                return True
        return False
        




