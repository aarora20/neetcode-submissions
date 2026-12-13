class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        total_nums = len(nums)
        total_no_duplicate = len(set(nums))
        return (total_nums != total_no_duplicate)
        