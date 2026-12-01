class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}

        for num in nums:
            if num not in freq:
                freq[num] = 0
            freq[num] += 1
        
        sorted_list = sorted(freq, key=freq.get, reverse=True)

        return sorted_list[:k]