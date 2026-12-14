class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dup = set()
        for i , n in enumerate(nums):
            if n in dup:
                return True
            else:
                dup.add(n)
        return False


        