class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # cannot use sliding window since there are negative numbers

        # compute prefix sum first
        prefixSum = [0] * (len(nums) + 1)
        for i in range(1, len(nums) + 1):
            prefixSum[i] = prefixSum[i - 1] + nums[i - 1]
        
        freq = {0: 1}
        res = 0
        for i in range(1, len(nums) + 1):
            if prefixSum[i] - k in freq:
                res += freq[prefixSum[i] - k]
            
            freq[prefixSum[i]] = 1 + freq.get(prefixSum[i], 0)
        
        return res
        
