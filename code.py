class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        n=len(nums)
        s=0
        for i in range(n):
            s=s+nums[i]
        if s%k==0:
            return 0
        else :
            return s%k

        
