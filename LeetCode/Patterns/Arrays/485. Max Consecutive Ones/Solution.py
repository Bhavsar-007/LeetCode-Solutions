class Solution(object):
    def findMaxConsecutiveOnes(self, nums):
        concount=0
        maxcount=0
        for i in range(len(nums)):
            if nums[i]==1:
                concount+=1
                if concount>maxcount:
                    maxcount=concount
            else:
                concount=0

        return maxcount  
        