class Solution:
    def findMin(self, nums: List[int]) -> int:
        l, r = 0, len(nums)-1
        min_num = nums[0]

        while l <= r:
            # if nums[l:r+1] is sorted
            if nums[l] < nums[r]:
                min_num = min(min_num, nums[l])
                break

            # if nums[l: r+1] is not sorted
            m = (l+r) // 2
            min_num = min(min_num, nums[m])

            # move l or r 
            if nums[l] <= nums[m]:
                l = m + 1
            else:
                r = m - 1
        
        return min_num

