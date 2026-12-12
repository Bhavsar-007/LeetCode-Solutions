class Solution(object):
    def arrayChange(self, nums, operations):

        # Step 1: Store each number and its index
        pos = {num: i for i, num in enumerate(nums)}

        # Step 2: Process every operation
        for old, new in operations:

            # Step 3: Find the index of the old number
            i = pos.pop(old)

            # Step 4: Replace old number with new number
            nums[i] = new

            # Step 5: Update dictionary
            pos[new] = i

        # Step 6: Return updated array
        return nums
