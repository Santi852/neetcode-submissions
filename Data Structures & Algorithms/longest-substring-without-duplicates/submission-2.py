class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0, 1
        mres = 0
        res = 0
        if len(s) == 0:
            return 0
        while r < len(s) - 1:
            mres = max(mres, res)
            res = r - l
            if s[l] == s[r]:
                l = r
                r = l + 1
            else:
                r += 1
        return mres
            
        