class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i, j = 0, len(numbers)-1

        while i<j:
            current_sum = numbers[i] + numbers[j]
            if current_sum > target:
                j=j-1 # with j kept as is, none of the left elements combined with j can possibly give target as they'll necessarily give >= current_sum
            elif current_sum < target:
                i=i+1 # with i kept as is, none of the right elements combined with i can possibly give target as they'll necessarily give <= current_sum
            else:
                return [i+1,j+1] # 1 indexed