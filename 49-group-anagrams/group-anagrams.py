class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        strings_table = {}

        for string in strs:
            sorted_string = ''.join(sorted(string))

            if sorted_string not in strings_table:
                strings_table[sorted_string] = []

            strings_table[sorted_string].append(string)

        return list(strings_table.values())