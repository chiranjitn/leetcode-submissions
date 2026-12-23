class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        a = set()
        i = 0
        j = 0
        ml = 0 

        for j in range(0, len(s)):
            while s[j] in a:
                a.remove(s[i])
                i += 1

            a.add(s[j])

            ws = j - i + 1
            ml = max(ws, ml)
            j += 1
        return ml