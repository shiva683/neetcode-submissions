class Solution:
    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0

        while i < len(s):
            delim = s.find("#", i)
            length = int(s[i:delim])
            start = delim + 1
            end = start + length
            decoded.append(s[start:end])
            i = end

        return decoded