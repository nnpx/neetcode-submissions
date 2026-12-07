class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # hash map {character: last_index} ex. {z: 3, x: 1, y: 2}
        # length

        # l, r = 0, 0
        # while l < len(s) and r < len(s):
            # check if char (r) is in hash map or not. 
                # if no -> add.
                # if yes ->
                    # update l to be max(last_index of char (from hash map) + 1, l)
                    # update hash map val
                # calculate len of window -> update the length
                # r += 1
                
        hash_map = {}
        length = 0
        l, r = 0, 0

        while l < len(s) and r < len(s):
            if not s[r] in hash_map:
                hash_map[s[r]] = r
            else:
                l = max(hash_map.get(s[r]) + 1, l)
                hash_map[s[r]] = r

            length = max(length, r-l+1)
            r += 1
        
        return length