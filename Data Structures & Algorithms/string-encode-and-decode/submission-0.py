class Solution:

    def encode(self, strs: List[str]) -> str:
        
        new_list = []

        for s in strs:
            new_list.append(f"{len(s)}_{s}")
        
        return "".join(new_list)

    def decode(self, s: str) -> List[str]:
        result = []
        while len(s)>0:
            number, rest = s.split("_", 1)
            length = int(number)
            word = rest[0:length]
            s = rest[length:]
            result.append(word)

        return result


