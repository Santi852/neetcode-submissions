class Solution:
    def climbStairs(self, n: int) -> int:
        one, two = 2, 3
        if n == 3:
            return 3
        if n == 2:
            return 2
        if n == 1:
            return 1

        for i in range(n - 4):
            temp = one
            one = one + two
            two = temp

        return one
        

        

        