class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        numZeros = numOnes = numTwos = 0
        for num in nums:
            if num == 0:
                numZeros += 1
            elif num == 1:
                numOnes += 1
            else:
                numTwos += 1
        
        for i in range(len(nums)):
            if numZeros != 0:
                nums[i] = 0
                numZeros -= 1
                continue
            
            if numOnes != 0:
                nums[i] = 1
                numOnes -= 1
                continue
            
            if numTwos != 0:
                nums[i] = 2
                numTwos -= 1
        
        return nums



