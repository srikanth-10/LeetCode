class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        dict={}
        for i,ele in enumerate(nums):
            compliment= target-ele
            if compliment in dict:
                return[dict[compliment],i]
            dict[ele]=i

"""
for the case when multiple solutions and repeated integers in array
Core Logic
Initialize an empty hash map seen_indices mapping each integer to a list of indices where it appeared, and an empty result list.

Iterate through nums with index i and value num:

Compute complement = target - num.

If complement exists in seen_indices, iterate through every stored index prev_idx in seen_indices[complement] and append [prev_idx, i] to result.

Append the current index i to seen_indices[num].

Return result.

"""

        