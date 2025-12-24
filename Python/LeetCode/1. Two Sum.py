class Solution(object):
    def twoSum(self, nums, target):
        values = {}
        for key,value in enumerate(nums):
            needed=target-value
            if needed in values:
                return [values[needed],key]
            values[value]= key 