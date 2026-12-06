class Solution:
    def hammingWeight(self, n: int) -> int:
        res = 0
        while n > 0:
            res += n % 2 # n % 2 = 1 if last bit is 1
            n = n >> 1   # shift bit by 1
        return res