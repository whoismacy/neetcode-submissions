class Solution:
    def findMin(self, nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        res = nums[0]

        while left <= right:
            if nums[left] < nums[right]:
                res = min(res, nums[left])
                break

            mid = (right + left) // 2

            if nums[mid] >= nums[left]:
                left = mid + 1
                res = min(res, nums[mid])
            else:
                right = mid - 1
                res = min(res, nums[mid])
        return res
        