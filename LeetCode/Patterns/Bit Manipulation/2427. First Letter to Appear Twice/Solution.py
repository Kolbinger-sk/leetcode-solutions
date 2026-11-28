class Solution(object):
    def repeatedCharacter(self, s):
        listen = []

        for i in range(len(s)):
            if s[i] in listen:
                return s[i]

            listen.append(s[i])