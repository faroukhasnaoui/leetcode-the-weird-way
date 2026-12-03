from typing import List
import numpy as np


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        lo = min(nums)
        R = max(nums) - lo                 # value range = polynomial degree

        # Polynomial of degree ~2 billion won't fit in memory.
        # For huge ranges, fall back to the classic hash map.
        if R > 1 << 20:
            seen = {}
            for j, x in enumerate(nums):
                if target - x in seen:
                    return [seen[target - x], j]
                seen[x] = j

        # P(x) = sum x^(a_k)        -> which values exist
        # Q(x) = sum k * x^(a_k)    -> same, weighted by index
        # (shift every exponent by -lo so negatives work)
        P = np.zeros(R + 1)
        Q = np.zeros(R + 1)
        for k, a in enumerate(nums):
            P[a - lo] += 1
            Q[a - lo] += k

        # Multiply P * Q fast with the FFT
        size = 1 << (2 * R + 1).bit_length()
        PQ = np.fft.irfft(np.fft.rfft(P, size) * np.fft.rfft(Q, size), size)

        # Coefficient of x^target = i + j  (+ "same element twice" terms)
        t = target - 2 * lo
        diagonal = sum(k for k, a in enumerate(nums) if 2 * a == target)
        S = int(round(PQ[t])) - diagonal

        # i + j = S, so each i forces j = S - i
        for i, a in enumerate(nums):
            j = S - i
            if i < j < len(nums) and a + nums[j] == target:
                return [i, j]
