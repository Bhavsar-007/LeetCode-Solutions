class Solution(object):
    def reverse(self, x):
        sign = -1 if x < 0 else 1

        string = str(abs(x))

        reverse = string[::-1]

        result = int(reverse) * sign

        if result < -2**31 or result > 2**31 - 1:
            return 0 
        else:
            return result
        