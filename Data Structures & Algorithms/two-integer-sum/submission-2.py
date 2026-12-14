class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sum_dict = {}
        for i in range(len(nums)):
            a = target - nums[i]
            if a in sum_dict:
                return [sum_dict[a],i]
            sum_dict[nums[i]] = i 
