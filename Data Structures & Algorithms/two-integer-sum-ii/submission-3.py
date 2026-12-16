class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        l, r = 0, 1
        while l < len(numbers) - 1:
            diff = target - numbers[l]
            if diff == numbers[r]:
                return [l + 1, r + 1]
            r += 1
            if r == len(numbers):
                l += 1
                r = l + 1
        return []
        