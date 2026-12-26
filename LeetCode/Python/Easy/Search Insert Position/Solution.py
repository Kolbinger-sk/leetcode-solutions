class Solution(object):
    def searchInsert(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        count = 0
        for i, wert in enumerate(nums):
            if wert == target:
                return i
        
            
        if target not in nums:
            for i, wert in enumerate(nums):
                if target < wert:
                    return count
                count += 1

            return count