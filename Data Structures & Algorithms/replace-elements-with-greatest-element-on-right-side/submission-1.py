class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:

        if not arr:
            return []

        maxVal = arr[-1]

        for i in range(len(arr)-1, -1, -1):
            if i == len(arr)-1:
                continue
            curr = arr[i]
            arr[i] = maxVal
            maxVal = max(maxVal, curr)

        arr[-1] = -1
        return arr