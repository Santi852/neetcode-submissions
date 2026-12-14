class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dup = set()
        for i , n in enumerate(nums):
            if n in dup:
                return True
            else:
                dup.append(n)
        return False


        