from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0
        window1 = Counter(s1)
        window2 = Counter()
        n1 = len(s1)
        for right, c in enumerate(s2):
            window2[c] += 1
            if right - left + 1 > n1:
                window2[s2[left]] -= 1
                left += 1
            if window1 == window2:
                return True
        return False