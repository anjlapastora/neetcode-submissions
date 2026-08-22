from collections import defaultdict, Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}

        buckets = [[] for _ in range(len(nums) + 1)]

        for num in nums:
            counts[num] = counts.get(num, 0) + 1 
        
        for num, freq in counts.items():
            buckets[freq].append(num)
        
        clean_list = list(filter(None, buckets))

        result = sum([x for x in clean_list if x], [])[-k:]

        return result
