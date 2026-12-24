class Solution(object):
    def reverse(self, x):
        # sign = -1 if x < 0 else 1

        # rev = str(abs(x))[::-1]

        # limit = "2147483648" if sign == -1 else "2147483647"

        # if len(rev) > 10 or (len(rev) == 10 and rev > limit):
        #     return 0

        # return int(rev) * sign
        string = str(x)
        if string[0] == "-":
            return -int(string[1:][::-1])
        else:
            return int(string[::-1])