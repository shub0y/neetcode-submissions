class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defualtdict(list)
        for s in strs:
            sortredS = ''.join(sorted(s))
        return list(res.values())