class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        res = []
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        se = set(nums2)
        for num in set(nums1):
            if num in se:
                res.append(num)
        return res
        