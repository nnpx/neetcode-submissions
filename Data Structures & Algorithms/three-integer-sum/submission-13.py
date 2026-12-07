class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # initailze the res arr
        # sort nums
        # loop through each num
            # check if value > 0 -> break

            # check duplicate by if i>0 and num is the same as num before: continue

            # 2-pointer approach
            # initailize l, r = i+1, len(nums)-1
            # while l < r:
                # sum = n + nums[l] + nums[r]
                # if sum > 0: r -= 1. if sum < 0: l += 1.
                # if sum = 0: res.append()
                    # l+ r- -> while nums[l] same as nums[l-1] -> l+

        res = []
        nums.sort()

        for i, num in enumerate(nums):
            if num > 0:
                break
            if i > 0 and num == nums[i-1]:
                continue
            
            l, r = i + 1, len(nums)-1
            while l < r:
                sum = num + nums[l] + nums[r]

                if sum > 0:
                    r -= 1
                elif sum < 0:
                    l += 1
                else:
                    res.append([num, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l-1] and l < r:
                        l += 1
        return res