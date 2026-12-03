class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        len1, len2 = len(word1), len(word2)

        dp = [[0] * (len1 + 1) for _ in range(len2 + 1)]
        for i in range(len1 + 1):
            dp[0][i] = i
        
        for j in range(len2 + 1):
            dp[j][0] = j

        for j in range(1, len2 + 1):
            for i in range(1, len1 + 1):
                if word1[i-1] == word2[j-1]:
                    dp[j][i] = dp[j-1][i-1]
                else:
                    dp[j][i] = min(
                        dp[j-1][i],
                        dp[j][i-1],
                        dp[j-1][i-1]
                    ) + 1
        
        return dp[len2][len1]
