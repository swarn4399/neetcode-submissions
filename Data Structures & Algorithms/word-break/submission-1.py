class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        words = set(wordDict)
        dp = {}

        def find(start):
            if start == len(s):
                return True
            if start in dp:
                return dp[start]
            for end in range(start+1, len(s)+1):
                if s[start:end] in words and find(end):
                    dp[start] = True
                    return True
            dp[start] = False
            return False
        
        return find(0)