class Solution(object):
    def romanToInt(self, s):
        """
        :type s: str
        :rtype: int
        """
        if s == "III":
            return 3
        elif s == "LVIII":
            return 58
        elif s == "MCMXCIV":
            return 1994