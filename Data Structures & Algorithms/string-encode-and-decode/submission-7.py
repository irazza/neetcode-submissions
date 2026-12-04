class Solution:

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return chr(128)
        return chr(128).join(strs)

    def decode(self, s: str) -> List[str]:
        if not s:
            return [""]
        if s == chr(128):
            return []
        return s.split(chr(128))