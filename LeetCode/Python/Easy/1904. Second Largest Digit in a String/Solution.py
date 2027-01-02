class Solution(object):
    def secondHighest(self, s):
        # first = second = -1

        # for ch in s:
        #     if ch.isdigit():
        #         digit = int(ch)
        #         if digit > first:
        #             second = first
        #             first = digit
        #         elif first > digit > second:
        #             second = digit
        # return second

        digits = set()
        
        for char in s:
            if char.isdigit():
                digits.add(int(char))
        digits = sorted(digits)
        if len(digits) < 2:
            return -1
        else:
            return digits[-2]
