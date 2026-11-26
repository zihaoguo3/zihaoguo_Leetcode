class Solution(object):
    def finalPrices(self, prices):
        """
        :type prices: List[int]
        :rtype: List[int]
        """
        stack=[]
        ans=list(prices)
        for i in range(len(prices)):
            while stack and prices[i]<=stack[-1][0]:
                new_price,idx=stack.pop()
                ans[idx]=ans[idx]-prices[i]
            stack.append([prices[i],i])
        return ans



