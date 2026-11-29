class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        seen = set()
        maxsub = 0

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left  += 1
            seen.add(s[right])
            maxsub = max(maxsub,right - left + 1)
        return maxsub
## using variable length sliding window