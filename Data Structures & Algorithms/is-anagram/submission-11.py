class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        set1 = set()
        set2 = set()
        if len(s) != len(t):
            return False
        elif len(s) == 1 and s[0] == t[0]:
            return True
        for i, n in enumerate(s):
            set1.add(n)
            set2.add(t[i])
        if set1 == set2:
            return True
        return False


        
        