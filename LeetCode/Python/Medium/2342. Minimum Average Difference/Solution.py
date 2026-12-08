class Solution(object):
    def minimumAverageDifference(self, nums):
        sum1 = 0
        sum2 = sum(nums)
        div = 1
        lst =[]
        for i in range(len(nums)):
            sum1 += nums[i]
            div1 = sum1 // div
            div +=1
            sum2 -= nums[i]
            if (len(nums) - i -1) == 0:
                div2 = 0
            else:
                div2 = sum2 // (len(nums) - i -1)
            avg = abs(div1 - div2)
            lst.append(avg)
        min_val = min(lst)
        return lst.index(min_val)