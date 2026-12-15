class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        for i,n in enumerate(nums):
            count[n] = 1 + count.get(n, 0)
        return heapq.nlargest(k, count.keys(), key=count.get)