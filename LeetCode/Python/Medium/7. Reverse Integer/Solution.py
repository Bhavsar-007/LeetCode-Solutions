class Solution(object):
    def reverse(self, x):
        sign = -1 if x < 0 else 1

        string = str(abs(x))
        reverse = string[::-1]

        limit = "2147483648" if sign == -1 else "2147483647"

        if len(reverse) > 10 or (len(reverse) == 10 and reverse > limit):
            return 0

        return int(reverse) * sign