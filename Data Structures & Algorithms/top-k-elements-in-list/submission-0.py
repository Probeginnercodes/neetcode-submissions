class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
      
        counts = {}
        for num in nums:
            if num not in counts:
                counts[num] = 0
            counts[num] += 1

        sorted_items = sorted(counts.items(), key=lambda x: x[1], reverse=True)

        result = []
        for num, freq in sorted_items[:k]:
            result.append(num)

        return result