class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        '''
            case 1: positive numbers can have maximum product
            case 2: one +ve and one -ve can have minimum product
            case 3: two -ve numbers can have maximum product

         1. find maxProduct till current index
         2. find minProduct till current index (case 3)
         3. over all max
         loop from 1st index to last
          -> find maxproduct (maxpdt) of previous element and current element
          -> find min product(minPdt) of previous element and current element
          -> take the max of maxpdt, minpdt and current element
          -> take min of maxpdt,minpdt and current element
          -> take the over maximum product of max product
          -> return max
        '''

        maxProduct = nums[0]
        minProduct = nums[0]
        over_all_max = nums[0]
        for i in range(1, len(nums)):
            maxPdt = maxProduct * nums[i]
            minPdt = minProduct * nums[i]
            maxProduct = max(maxPdt,minPdt,nums[i])
            minProduct = min(maxPdt,minPdt,nums[i])
            over_all_max = max(over_all_max,maxProduct)
        return over_all_max
        