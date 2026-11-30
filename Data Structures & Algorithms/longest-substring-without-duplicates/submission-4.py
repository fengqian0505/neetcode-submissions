class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0
        last_seen = {}
        left = 0 # start idx of substring

        for right, ch in enumerate(s):
            if ch in last_seen and last_seen[ch] >= left:
                left = last_seen[ch] + 1
            max_len = max(max_len, right - left + 1)
            last_seen[ch] = right

        return max_len
        