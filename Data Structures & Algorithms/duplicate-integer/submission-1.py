class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        soln=set()
        for i in nums:
            if i in soln:
                return True
            else:
                soln.add(i)
        return False