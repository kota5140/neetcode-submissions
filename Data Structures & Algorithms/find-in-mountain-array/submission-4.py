from collections import defaultdict
class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        def getElement(index: int) -> int:
            val = 0
            if history[index] != 0:
                val = history[index] 
            else:
                val = mountainArr.get(index)
                history[index] = val
            return val

        n = mountainArr.length()
        history = defaultdict(int)
        lo, hi = -1, n
        while lo + 1 < hi:
            mid = lo + (hi - lo) // 2
            if getElement(mid) > getElement(mid+1):
                hi = mid
            else:
                lo = mid
        top = hi
        if getElement(top) < target:
            return -1
        elif getElement(top) == target:
            return top
        lo, hi = -1, top
        while lo + 1 < hi:
            mid = lo + (hi - lo) // 2
            if getElement(mid) >= target:
                hi = mid
            else:
                lo = mid
        if getElement(hi) == target:
            return hi

        lo, hi = top-1, n
        while lo + 1 < hi:
            mid = lo + (hi - lo) // 2
            if getElement(mid) <= target:
                hi = mid
            else:
                lo = mid   
        if hi != n and getElement(hi) == target:
            return hi
        return -1