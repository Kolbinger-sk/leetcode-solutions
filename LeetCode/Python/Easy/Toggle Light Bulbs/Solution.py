class Solution(object):
    def toggleLightBulbs(self, bulbs):
        """
        :type bulbs: List[int]
        :rtype: List[int]
        """
        an = []
        for i in bulbs:
            if i not in an:
                an.append(i)
            else:
                an.remove(i)
            
        an.sort()
        return an