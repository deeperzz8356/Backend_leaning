# all index must be different and all sum of 3 variable should be zero
def threesum(arr):
    n=len(arr)
    i=0
    k=n-1
    j=1
  
    if n<3:
        return []
    results=[]
    while i<k:
        print("entered loop")
        print(i,j,k)
        sums=arr[i]+arr[j]+arr[k]
        if sums==0 :
            print("codition checked")
          
            results.append([arr[i],arr[j],arr[k]])
            i+=1
            j+=1
            k=n-1
            
        elif j==n-2:
            i+=1
            print("2nd condtion",i,j,k)
            
            
        elif k>j:
            k-=1
            print("3rd condition",i,j,k)
           
        elif j==k:
            j+=1
            k=n-1
            print("4th condition",i,j,k)
        elif j>k:
            print("5th",i,j,k)
            break
           
    return results
           
            
     
       
            
    


inp=[0,1,1]
print(threesum(inp))
    