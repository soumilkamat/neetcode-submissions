class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0

        nums_set= set(nums)

        for n in list(nums_set):# removes duplicates
            if (n-1) not in nums_set:
                # leader
                # print(f"Leader {n}")
                length = 1
                while (n+length) in nums_set:
                    length +=1
                    # following
                    # print(f"Leader {n}- following {n+length}")
                longest=max(longest,length)
                # print(f"Longest {longest}")
        return longest