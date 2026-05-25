class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dupl_mp = {}
        for num in nums:
            if num in dupl_mp:
            # break out if any repeatition found
                return True
            else:
            # set a flag if not found
                dupl_mp[num] = 1
        # if not found through complete iteration
        return False    