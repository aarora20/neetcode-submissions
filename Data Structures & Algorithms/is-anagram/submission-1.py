class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        counts_s = {}
        counts_t = {}
        for c in s:
            counts_s[c] = counts_s.get(c,0) + 1
        for d in t:
            counts_t[d] = counts_t.get(d,0) + 1
        return counts_s == counts_t


        