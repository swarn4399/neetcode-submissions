class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        max_len = 0
        left = 0
        dict_s = defaultdict(int)
        for i in range(len(s)):
            dict_s[s[i]]+=1
            max_freq = max(dict_s.values())
            if (i-left+1-max_freq)<=k:
                curr_len = i-left+1
                max_len = max(max_len, curr_len)
            else:
                dict_s[s[left]]-=1
                left+=1

        return max_len
