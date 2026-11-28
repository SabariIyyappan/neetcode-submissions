class Solution:

    def encode(self, strs: List[str]) -> str:
        res = []

        for s in strs:
            length = len(s)
            res.append(f"{length}#")
            res.append(s)
        
        return "".join(res)

    def decode(self, s: str) -> List[str]:
        res = []

        curr = 0
        length = len(s)

        while curr < length:
            start = curr
            while s[curr] != "#":
                curr += 1
            
            count = int(s[start:curr])
            string_start = curr+1

            curr = string_start + count
            string = s[string_start: curr]
            res.append(string)
        
        return res
            
