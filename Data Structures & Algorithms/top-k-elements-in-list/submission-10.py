class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 1:1, 2:2, 3:3 val:freq
        # [0, 1, 2, 3, 4, 5, 6] len(nums)+1
        # [0, 1, 2, 3, 0, 0, 0]

        res = []

        # convert original nums into freq hash map
        hash_map = {}
        for num in nums:
            if num in hash_map:
                hash_map[num] += 1
            else:
                hash_map[num] = 1

        # convert hash_map into freq list
        freq_list = [[] for i in range(len(nums)+1)]
        for num, freq in hash_map.items():
            freq_list[freq].append(num)

        # loop backwards
        for i in range(len(freq_list)-1, 0, -1):
            if k == 0:
                break
            if freq_list[i] != 0:
                res += freq_list[i]
                k -= len(freq_list[i])

        return res
