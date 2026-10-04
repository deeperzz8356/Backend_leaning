# import numpy as np

"""Build a DataAnalyzer that calculates:
	• Count
	• Sum
	• Mean
	• Minimum
	• Maximum
	• Unique values
	• Duplicates
	• Frequency map
    • Sorted unique values
"""



def DataAnalyzer(arr=[1,2,3,4,5,6]):
    print(f"Count:        {len(arr)}")
    print(f"Sum:          {sum(arr)}")
    # print(f"Mean:         {np.mean(arr)}")
    print(f"Min:          {min(arr)}")
    print(f"Max:          {max(arr)}")
    print(f"Unique:       {sorted(set(arr))}")
    print(f"Duplicates:   {[x for x, c in arr.items() if c > 1]}")
    print(f"Frequency:    {dict(arr)}")
    print(f"Sorted Unique:{sorted(set(arr))}")
   
DataAnalyzer()

