class Solution(object):
    def sortColors(self, nums):
        mid, low = 0,0
        high = len(nums) -1
        while mid <= high:
            if nums[mid] == 0:
                nums[low], nums[mid] = nums[mid], nums[low]
                mid += 1
                low += 1
            elif nums[mid] == 2:
                nums[mid], nums[high] = nums[high], nums[mid]
                high -=1
            else:
                mid +=1
