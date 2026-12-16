class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        res, count = 0, 0
        threshold = len(nums) // 2

        for num in nums:
            if count <= 0:
                res = num
                
            if num != res:
                count -= 1
                continue
            
            count += 1
            
        return res