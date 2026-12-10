"""The usual answer: a sliding window that jumps past the previous copy of a letter.
O(n) time, O(min(n, alphabet)) space."""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last = {}                          # letter -> index where it was last seen
        left = best = 0
        for right, ch in enumerate(s):
            if ch in last:
                left = max(left, last[ch] + 1)   # never move left backwards ("abba")
            last[ch] = right
            best = max(best, right - left + 1)
        return best
