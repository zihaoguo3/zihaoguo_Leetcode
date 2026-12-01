class Solution(object):
    def minimumSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n=len(nums)
        prefix_min=[0]*n
        suffix_min=[0]*n
        prefix_min[0] = nums[0]
        for i in range(1,n):
            prefix_min[i]=min(prefix_min[i-1],nums[i])
        suffix_min[n-1]=nums[n-1]
        for i in range(n-2,-1,-1):
            suffix_min[i]=min(suffix_min[i+1],nums[i])
        ans=float('inf')
        for j in range(1,n-1):
            if prefix_min[j-1]<nums[j] and suffix_min[j+1]<nums[j]:
                total=prefix_min[j-1]+nums[j]+suffix_min[j+1]
                if ans>total:
                    ans=total
        return ans if ans<float('inf') else -1
                

        
        


