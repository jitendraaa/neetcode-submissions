class Solution:
    def number_of_ones(self, number):
        if number//2 == 0:
            return number%2
        else:
            return (number%2) + (self.number_of_ones(number//2))

    def hammingWeight(self, n: int) -> int:
        return self.number_of_ones(n)