class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Define two separate hash tables for 's' and 't'
        first_table = {}
        second_table = {}
        for char in s:
            first_table[char] = first_table.get(char, 0) + 1
        for char in t:
            second_table[char] = second_table.get(char, 0) + 1
        return first_table == second_table