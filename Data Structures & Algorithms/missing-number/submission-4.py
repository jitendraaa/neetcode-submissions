class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        sum = 0
        length = len(nums)
        expected = (length * (length+1))//2
        for num in nums:
            sum += num
        return abs(expected-sum)