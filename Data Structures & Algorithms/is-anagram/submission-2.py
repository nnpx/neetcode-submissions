class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_hash = {}
        for char in s:
            if s_hash.get(char):
                s_hash[char] += 1
            else:
                s_hash[char] = 1

        t_hash = {}
        for char in t:
            if char in t_hash:
                t_hash[char] += 1
            else:
                t_hash[char] = 1

        return s_hash == t_hash