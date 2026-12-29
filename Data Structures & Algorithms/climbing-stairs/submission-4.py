class Solution:
    def climbStairs(self, n: int) -> int:
        minus2 = 1
        minus1 = 1

        for i in range(n - 1):
            temp = minus1 + minus2
            minus1, minus2 = temp, minus1
        return minus1
