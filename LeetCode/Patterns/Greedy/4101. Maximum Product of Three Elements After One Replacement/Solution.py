class Solution(object):
    def maxProduct(self, nums):
        large, second_large = 0,0

        for num in nums:
            num = abs(num)

            if num > large:
                second_large = large
                large = num
            elif num > second_large:
                second_large = num
        return large * second_large * 100000