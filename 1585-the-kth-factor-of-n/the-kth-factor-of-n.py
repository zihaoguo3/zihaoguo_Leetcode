class Solution(object):
    def kthFactor(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: int
        """
        ans_list=[]
        for i in range(1,n+1):
            if n%i==0:
                ans_list.append(i)
        return ans_list[k-1] if len(ans_list)>=k else -1
        