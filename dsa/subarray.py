# import array
# from turtle import right


# def maxSubArray(nums: list[int]) -> int:
#     if not nums:
#         return 0

#     current_sum = max_sum = nums[0]
#     for num in nums[1:]:
#         current_sum = max(num, current_sum + num)
#         max_sum = max(max_sum, current_sum)

#     return max_sum

nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
# print(maxSubArray(nums))



def productExceptSelf(nums:list[int]):
        n=len(nums)
        answer=[1]*n
        left=1
        for i in range(n):
            answer[i]*=left
            left*=nums[i]
        
        right=1
        for j in range(n-1,-1,-1):
            answer[j]*=right
            right*=nums[j]
        
        return answer
print(productExceptSelf(nums))          
        