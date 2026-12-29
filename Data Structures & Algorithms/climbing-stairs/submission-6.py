class Solution:
    def climbStairs(self, n: int) -> int:
        minus1, minus2 = 1, 1
        for i in range(n - 1):
            minus1, minus2 = (minus1 + minus2), minus1
        return minus1
