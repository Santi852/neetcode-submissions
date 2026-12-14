class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dup = []
        for i , n in enumerate(list):
            if n in dup:
                return False
            else:
                dup.append(n)
        return True


        