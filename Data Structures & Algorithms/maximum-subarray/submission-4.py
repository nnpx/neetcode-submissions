class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # if current val > prev sum + current val -> move l = r
        # if 0 > prev sum -> move l = r

        if len(nums) == 1:
            return nums[0]

        l, r = 0, 1
        prev_sum = nums[0]
        max_sum = nums[0]
        while r < len(nums):
            if 0 > prev_sum:
                l = r
                max_sum = max(max_sum, nums[r])
                prev_sum = nums[r]
            else:
                max_sum = max(max_sum, prev_sum + nums[r])
                prev_sum = prev_sum + nums[r]
            r += 1

        return max_sum
