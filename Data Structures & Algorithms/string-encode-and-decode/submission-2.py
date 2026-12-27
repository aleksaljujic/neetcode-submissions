class Solution:

    def encode(self, strs: List[str]) -> str:
        enstr = ""

        for s in strs:
            enstr += f"{len(s)}#{s}"

        return enstr

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j+=1
            n = int(s[i:j])
            res.append(s[j+1:j+n+1])
            i = j + n + 1
        return res


