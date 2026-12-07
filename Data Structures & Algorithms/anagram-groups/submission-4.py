class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # ((0, 1, 0, ...)): [w1,w2]

        # loop through each word
            # convert word into List -> tuple
            # add tuple as key to central hash map with value as [word]

        # return value fo hash map

        hash_map = {}
        for word in strs:
            # convert str into tuple of character freq
            word_freq_list = [0] * 26
            for char in word:
                char_i = ord(char) - ord("a")
                word_freq_list[char_i] += 1
            word_freq_tuple = tuple(word_freq_list)

            # add tuple into hash map
            if word_freq_tuple in hash_map:
                hash_map[word_freq_tuple].append(word)
            else:
                hash_map[word_freq_tuple] = [word]

        return [val for val in hash_map.values()]