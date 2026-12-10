class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Every position j is a dot at height prev[j] = index of the previous copy of s[j]
        # (-1 if none). A window s[i..j] has no repeats  <=>  every dot up to j is below i
        #                                                <=>  the tallest dot so far is below i.
        last = {}       # letter -> its last index = the height of its next dot
        stairs = -1     # running maximum of the dot heights: the staircase
        best = 0
        for j, ch in enumerate(s):
            stairs = max(stairs, last.get(ch, -1))
            # best start is stairs + 1, so the length is the gap
            # between the diagonal (height j) and the staircase
            best = max(best, j - stairs)
            last[ch] = j
        return best
