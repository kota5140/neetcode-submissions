class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        if not nums:
            return False
        # 末尾の nums[0] と同じ値を除去(ここが最悪 O(n))
        n = len(nums)
        while n > 1 and nums[n - 1] == nums[0]:
            n -= 1

        # 以降は I と同じ:回転位置を探す
        left, right = 0, n - 1
        while left < right:
            mid = left + (right - left) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        rot = left

        # 仮想インデックスで通常の二分探索
        left, right = 0, n - 1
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