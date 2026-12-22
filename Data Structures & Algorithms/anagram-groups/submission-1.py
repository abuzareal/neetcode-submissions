class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        ans = []
        for word in strs:
            self.checkAnagram(word, res)
        
        return list(res.values())

    def checkAnagram(self, word: str, res: dict[str, list[str]]):
        a = "".join(sorted(word))
        if a in res:
            res[a].append(word)
        else:
            res[a] = [word]
