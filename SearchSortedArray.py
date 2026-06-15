class Solution:
    def search(self, nums: List[int], target: int) -> int:
        a=set(nums)
        if target in a:
            return(nums.index(target))
        else:
            return(-1)
