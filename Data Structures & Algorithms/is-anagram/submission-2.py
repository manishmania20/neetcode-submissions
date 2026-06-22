class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Define two separate hash tables for 's' and 't'
        first_table = {}
        second_table = {}
        for char in s:
            if char in first_table:
                first_table[char] += 1
            else:    
                first_table[char] = 1
        for char in t:
            if char in second_table:
                second_table[char] += 1
            else:
                second_table[char] = 1
        print(first_table)
        print(second_table)
        return first_table == second_table