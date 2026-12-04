class Solution:
    def partition(self, nums: List[int], p: int, r: int):
        x = nums[r]
        i = p-1
        for j in range(p, r):
            if nums[j] > x:
                i += 1
                nums[i], nums[j] = nums[j], nums[i]
        nums[i+1], nums[r] = nums[r], nums[i+1]
        return i+1

    def quick_select(self, nums: List[int], p: int, r: int, k: int):
        # Returns the k-th largest element (1-based k)
        if p == r:
            return nums[p]

        pivot_index = self.partition(nums, p, r)
        count = pivot_index - p + 1  # number of elements >= pivot

        if count == k:
            return nums[pivot_index]
        elif count > k:
            return self.quick_select(nums, p, pivot_index - 1, k)
        else:
            return self.quick_select(nums, pivot_index + 1, r, k - count)

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = defaultdict(int)
        for n in nums:
            d[n] += 1
    
        # Find the k-th largest frequency
        freqs = d.items()
        threshold = self.quick_select([x[1] for x in freqs], 0, len(freqs) - 1, k)

        # Collect elements with frequency >= threshold
        return [num for num, f in freqs if f >= threshold]