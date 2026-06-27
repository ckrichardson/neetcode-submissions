class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        len_s = len(s)
        len_t = len(t)

        if len_s != len_t: return False

        table = dict()

        for i in range (len_s):
            char = s[i]

            if char not in table:
                table[char] = 1
            else:
                table[char] += 1

        print(table)
        

        for j in range(len_t):
            char = t[j]

            if char not in table:
                return False

            if char in table:
                table[char] -= 1
                
        for value in table.values():
            if value != 0: return False

        return True

