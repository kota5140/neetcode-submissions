class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left, right = max(weights), sum(weights)
        while left <= right:
            mid = left + (right - left) // 2
            days_required = 1
            total_load = 0
            for weight in weights:
                if total_load + weight > mid:
                    total_load = 0
                    days_required += 1
                    if days_required > days:
                        break
                total_load += weight
            if days_required > days:
                left = mid + 1
            else:
                right = mid - 1
        return left