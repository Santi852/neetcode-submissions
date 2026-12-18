class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count = {}
        backup = {}
        for i in range(len(s1)):
            count[s1[i]] = 1 + count.get(s1[i], 0)
            backup[s1[i]] = 1 + backup.get(s1[i], 0)
        l = 0
        for r, n in enumerate(s2):
            if not n in count:
                l += 1
            elif n in count and count[n] != 0:
                count[n] = 1 - count.get(n, 0)
                l += 1
            else:
                count = backup
        if max(count.values()) == 0:
            return True
        return False

        