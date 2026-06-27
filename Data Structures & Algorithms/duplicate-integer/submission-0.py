class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        length = len(nums)

        if length == 0 or length == 1: return False

        table = dict()

        for i in nums:
            if i in table:
                return True
            else:
                table[i] = 0

        return False

