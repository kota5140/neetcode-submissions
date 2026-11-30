class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        res = []
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        for num in set(nums1):
            if num in set(nums2):
                res.append(num)
        return res
        