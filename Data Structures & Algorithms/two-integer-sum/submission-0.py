class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        prevMap ={} # val: i
        for i, n in enumerate(nums):
            diff = target - n
            if diff in prevMap:
                return [prevMap[diff], i]
            prevMap[n] = i
        return [0,0]