class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        tmp = {}
        for i, n in enumerate(nums):
            tmp[n] = i
        
        for i, n in enumerate(nums):
            if target - n in tmp:
                j = tmp[target-n]
                if i != j:
                    return [i, j] if i<j else [j, i]