class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        if not nums:
            return False
        n = len(nums)
        while n > 1 and nums[n-1] == nums[0]:
            n -= 1
        left, right = 0, n-1
        while left < right:
            mid = left + (right - left) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        rot = left
        left, right = 0, n-1
        while left <= right:
            mid = left + (right - left) // 2
            rot_mid = (mid + rot) % n
            if nums[rot_mid] == target:
                return True
            elif nums[rot_mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return False