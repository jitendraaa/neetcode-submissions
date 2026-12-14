class Solution:
    def count_ones(self, n):
        count = 0
        while n:
            n &= n-1
            count += 1
        return count

    def countBits(self, n: int) -> List[int]:
        result = []
        for i in range(0, n+1):
            result.append(self.count_ones(i))
        return result