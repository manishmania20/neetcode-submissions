class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
    # Define the hash table -- seen
        seen = {}
        for index, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                return [seen[complement], index]
            # Store values in seen
            seen[num] = index