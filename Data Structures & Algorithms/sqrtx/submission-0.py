class Solution:
    def mySqrt(self, x: int) -> int:
        left, right = 0, 2**31-1
        while left <= right:
            mid = left + (right - left) // 2
            if x > mid**2:
                left = mid + 1
            elif x < mid**2:
                right = mid - 1
            else:
                return mid
        return left-1