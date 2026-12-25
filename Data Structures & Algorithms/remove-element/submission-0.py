class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = len(nums)
        for num in nums:
            if num == val:
                k -= 1
        
        valFreq = len(nums) - k
        left, right = 0, len(nums) - 1
        numSwaps = 0
        while numSwaps <= valFreq and left < right:
            # case 1: left and right == val
            # case 2: left == val, right doesn't
            # case 3: right == val, left doesn't 
            # case 4: left and right != val (update and continue)
            if nums[left] == val: # cases 1 and 2
                if nums[right] == val:
                    # because everything past right would have been swapped already
                    right -= 1 
                else:
                    # swap left and right
                    nums[left] = nums[right]
                    nums[right] = val
                    left += 1
                    right -= 1
                    numSwaps += 1
            elif nums[right] == val: # case 3 only
                right -= 1
            else: # case 4
                left += 1
        
        return k


