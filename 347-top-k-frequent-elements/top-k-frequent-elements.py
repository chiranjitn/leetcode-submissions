class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}

        for i in nums:
            freq[i] = freq.get(i, 0) + 1

        sorted_freq = sorted(freq, key=lambda z: freq[z], reverse=True)

        return sorted_freq[:k]