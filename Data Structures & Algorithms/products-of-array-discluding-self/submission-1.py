class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # initialize output arr (same len asn nums) prefill with 1
        # calculate prefix -> update output arr
            # set prefix = 1
            # loop from 0 to len(output)-1: set output in i index as prefix -> prefix*nums[i]
        # calculate suffix -> update output arr
            # set suffix = 1
            # loop reverse order (len(output)-1 -> 0): set output in i index as suffix -> suffix*nums[i]
        # return output

        n = len(nums)
        output = [1] * n

        # prefix
        prefix = 1
        for i in range(n):
            output[i] = prefix
            prefix *= nums[i]

        # suffix
        suffix = 1
        for i in range(n-1, -1, -1):
            output[i] *= suffix
            suffix *= nums[i]

        return output