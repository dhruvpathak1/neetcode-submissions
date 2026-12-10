class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        
        maxCount = 0
        counter = 0
        
        for i in nums:
            if i != 1:
                maxCount = max(maxCount, counter)
                counter = 0
            else:
                counter +=1

        maxCount = max(maxCount, counter)
        
        return maxCount
        