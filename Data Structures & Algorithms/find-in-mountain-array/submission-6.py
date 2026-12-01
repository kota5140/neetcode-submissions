class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        def getElement(index: int) -> int:
            val = 0
            if index in history:
                val = history[index] 
            else:
                val = mountainArr.get(index)
                history[index] = val
            return val

        n = mountainArr.length()
        history = {}
        lo, hi = -1, n
        while lo + 1 < hi:
            mid = lo + (hi - lo) // 2
            if mid + 1 < n and getElement(mid) > getElement(mid+1):
                hi = mid
            else:
                lo = mid
        top = hi
        if getElement(top) < target:
            return -1
        elif top < n and getElement(top) == target:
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