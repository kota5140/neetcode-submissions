class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        n = len(nums)
        lo, hi = max(nums)-1, sum(nums)+1
        while lo + 1 < hi:
            mid = lo + (hi - lo) // 2
            total = 0
            max_value =0
            k_candidate = 1
            for num in nums:
                if total + num > mid:
                    if max_value < total:
                        max_value = total
                    total = 0
                    k_candidate += 1
                total += num
            if k_candidate <= k:
                hi = mid
            else:
                lo = mid
        return hi

