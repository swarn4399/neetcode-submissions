class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        dict_s = defaultdict(int)
        max_len = 0
        left = 0

        for i in range(len(s)):
            if s[i] in dict_s.keys() and dict_s[s[i]]>=left:
                left = dict_s[s[i]]+1
            dict_s[s[i]] = i
            curr_len = i-left+1
            max_len = max(max_len, curr_len)

        return max_len