class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        
        num_set = set(nums)
        max_l = 0

        for num in num_set:
            if num - 1 not in num_set:
                curr_num = num
                curr_l = 1
                
                while curr_num + 1 in num_set:
                    curr_num += 1
                    curr_l += 1
                
                if curr_l > max_l:
                    max_l = curr_l

        return max_l