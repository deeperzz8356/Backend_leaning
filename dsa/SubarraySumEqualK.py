import array

def subarraySum( nums:list[int], k: int) -> int:
        count=0
        i,j=0,1
        
        while i<j:
            if sum(nums[i:j+1])==k:
                count+=1
            if j==len(nums):
                i+=1
                j=i+1
            else:
                j+=1
            
        return count
nums=[1,1,1]
k=2
print(subarraySum(nums,k))
            

        