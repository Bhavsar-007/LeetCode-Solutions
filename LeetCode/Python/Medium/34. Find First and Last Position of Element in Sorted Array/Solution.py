class Solution(object):
    def searchRange(self, nums, target):
        l,r = 0 , len(nums)-1
        lst = [-1,-1]
        while l <= r:
            m = (l+r)//2
            
            if nums[m] == target:
                start =m 
                while start > 0 and nums[start - 1] == target:
                    start -= 1
                end = m

                while end +1 < len(nums) and nums[end +1] == target:
                    end +=1
                lst[0] = start
                lst[1] = end
                return lst
            elif nums[m] > target:
                r = m -1 
            else:
                l = m +1
        return lst
