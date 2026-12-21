def findMedianSortedArrays(self, nums1, nums2):
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1       # always binary-search the shorter
    m, n = len(nums1), len(nums2)
    half = (m + n + 1) // 2

    left, right = 0, m
    while left <= right:
        i = (left + right) // 2           # partition index in nums1
        j = half - i                       # partition index in nums2

        maxLeft1  = float("-inf") if i == 0 else nums1[i - 1]
        minRight1 = float("inf")  if i == m else nums1[i]
        maxLeft2  = float("-inf") if j == 0 else nums2[j - 1]
        minRight2 = float("inf")  if j == n else nums2[j]

        if maxLeft1 <= minRight2 and maxLeft2 <= minRight1:
            # valid partition found
            if (m + n) % 2 == 1:
                return float(max(maxLeft1, maxLeft2))
            return (max(maxLeft1, maxLeft2) + min(minRight1, minRight2)) / 2.0
        elif maxLeft1 > minRight2:
            right = i - 1                 # too many from nums1 → move left
        else:
            left = i + 1                  # too few from nums1 → move right   