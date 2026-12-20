class Solution:
    # def HashableCounter(self, s: str) -> str:
    #     hc = {}
    #     for i in range(len(s)):
    #         hc[s[i]] = hc.get(s[i], 0) + 1
    #     print(str(hc))
    #     return str(hc)
    def HashableCounter(self, s: str) -> str:
        return str(sorted(s))
        
    def validAnagram(self, s: str, t: str) -> bool:
        return HashableCounter(s) == HashableCounter(t)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hcMap = {} # hc: i
        ans = []
        for word in strs:
            # print(word)
            hc = self.HashableCounter(word)
            if hc in hcMap:
                matchingGrp = ans[hcMap[hc]]
                matchingGrp.append(word)
            else:
                ans.append([word])
                hcMap[hc] = len(ans) -1
        return ans

        