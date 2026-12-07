class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        set_nums = set(nums)
        set_n = len(set_nums)

        return not (set_n == len(nums))