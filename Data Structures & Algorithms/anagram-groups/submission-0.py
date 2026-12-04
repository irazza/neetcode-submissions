class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)
        for s in strs:
            s_freq = [0] * 26
            for c in s:
                 s_freq[ord(c) - ord('a')] += 1
            
            d[tuple(s_freq)].append(s)
        
        return list(d.values())