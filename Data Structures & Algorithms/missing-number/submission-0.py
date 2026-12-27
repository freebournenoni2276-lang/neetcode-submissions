class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n =  len(nums)
        sumN = (n*(n+1))//2
        arrS = sum(nums)

        diff = sumN - arrS

        return diff