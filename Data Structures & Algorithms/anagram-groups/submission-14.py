# from sortedcontainers import SortedDict

class Solution:
    # def HashableCounter(self, s: str) -> str:
    #     hc = SortedDict()
    #     for i in range(len(s)):
    #         hc[s[i]] = hc.get(s[i], 0) + 1
    #     # print(str(hc))
    #     return str(hc)
    def HashableCounter(self, s: str) -> str:
        return "".join(sorted(s))
        
    def validAnagram(self, s: str, t: str) -> bool:
        return HashableCounter(s) == HashableCounter(t)

    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # n: no. of words
        # m: avg len of each
        hcMap = {} # hc: i
        ans = []
        for word in strs: # O(n.m.log(m))
            # print(word)
            hc = self.HashableCounter(word) # O(m.log(m))
            if hc in hcMap: # O(1)
                matchingGrp = ans[hcMap[hc]] # O(1)
                matchingGrp.append(word) # amortized avg O(1),worst case O(m)
            else: # O(1)
                ans.append([word]) # amortized avg O(1),worst case O(m)
                hcMap[hc] = len(ans) -1 # O(1)
        return ans

        