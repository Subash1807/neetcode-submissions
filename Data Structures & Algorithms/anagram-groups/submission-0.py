class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = {}
        for str in strs:
            sort = ''.join(sorted(str))
            if sort not in res:
                res[sort] = []
            res[sort].append(str) 
        return list(res.values())

            


        