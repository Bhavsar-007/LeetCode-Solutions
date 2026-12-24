class Solution(object):
    def rearrangeArray(self, nums):
        p = 0
        n =1
        alter = [0]* len(nums)
        for num in nums:
            if num > 0:
                alter[p] = num
                p +=2
            else:
                alter[n] = num
                n +=2
        return alter