class Solution:
    def climbStairs(self, n: int) -> int:
        def repetition(n, cache):
            if n == 1:
                return 1
            if n == 2:
                return 2
            if n == 3:
                return 3
            
            res = repetition(n - 1, cache) + repetition(n - 2, cache)

            return res
        return repetition(n, {})
        

        

        