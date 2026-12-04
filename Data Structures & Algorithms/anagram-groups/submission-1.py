class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = defaultdict(list)

        for word in strs:
            word_count = [0]*26
            for c in word:
                word_count[ord(c)-ord("a")] += 1
            
            word_count = tuple(word_count)
            anagrams[word_count].append(word)
        
        return [v for k, v in anagrams.items()]