class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
    
# version 2

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
     
        return len(nums)!=len(set(nums))
    
#53. Maximum Subarray
# Medium
# Topics
# premium lock icon
# Companies
# Given an integer array nums, find the subarray with the largest sum, and return its sum.

