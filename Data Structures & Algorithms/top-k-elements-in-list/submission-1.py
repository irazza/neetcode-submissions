class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        for n in nums:
            counts[n] += 1
        
        counts = [(v, k) for k, v in counts.items()]
        counts.sort(reverse=True)

        return [x[1] for x in counts[:k]]