class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        nums2 = [0]*(2*len(nums))
        l = len(nums)

        for index,num in enumerate(nums):
            nums2[index] = num
            nums2[index+l] = num
        
        return nums2
        