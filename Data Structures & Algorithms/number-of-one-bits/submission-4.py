class Solution:
    def number_of_ones(self, n):
        count = 0
        while n:
            n &= n-1
            count += 1
        return count

    def hammingWeight(self, n: int) -> int:
        return self.number_of_ones(n)