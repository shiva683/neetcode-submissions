class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        left,right=0,len(nums)-1
        while left<right :
            currsum=nums[left]+nums[right]
            if currsum==target: return [left+1,right+1]
            elif currsum>target : right-=1
            elif currsum<target: left+=1
        return []