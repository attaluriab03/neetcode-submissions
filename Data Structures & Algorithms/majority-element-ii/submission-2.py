class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        # there can only be at most 2 majority elements
        candidateOne = countOne = candidateTwo = countTwo = 0
        for num in nums:
            # need to check num against candidate matches first since there are 2
            # countOne could be 0 while num is actually candidateTwo, but it would get reassigned to candidateOne if you check the counts first
            if num == candidateOne:
                countOne += 1
            elif num == candidateTwo:
                countTwo += 1
            elif countOne == 0:
                candidateOne = num
                countOne = 1
            elif countTwo == 0:
                candidateTwo = num
                countTwo = 1
            else:
                countOne -= 1
                countTwo -= 1
            
        
        freqOne = freqTwo = 0
        for num in nums:
            if num == candidateOne:
                freqOne += 1
            elif num == candidateTwo:
                freqTwo += 1
        
        ans = []
        if freqOne > (len(nums) // 3):
            ans.append(candidateOne)
        if freqTwo > (len(nums) // 3):
            ans.append(candidateTwo)
        return ans
               
            

        



