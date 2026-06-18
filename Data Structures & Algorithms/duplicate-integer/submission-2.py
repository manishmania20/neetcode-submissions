class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # Define a Hash Set -- seen
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False
