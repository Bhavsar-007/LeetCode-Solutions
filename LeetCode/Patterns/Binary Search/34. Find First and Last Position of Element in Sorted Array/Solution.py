class Solution(object):
    def searchRange(self, nums, target):
        def find_bound(find_first):
            l, r = 0, len(nums) - 1
            bound = -1
            while l <= r:
                m = l + (r - l) // 2
                if nums[m] == target:
                    bound = m
                    if find_first:
                        r = m - 1   
                    else:
                        l = m + 1 
                elif nums[m] < target:
                    l = m + 1
                else:
                    r = m - 1
            return bound

        first = find_bound(True)
        if first == -1:
            return [-1, -1]
        last = find_bound(False)
        return [first, last]