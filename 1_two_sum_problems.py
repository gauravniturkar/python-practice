class Solution(object):
    def twoSum(self, nums, target):

        result = []
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if nums[i] + nums[j] == target:
                    result = [i, j]

        return result

# this solution has a time complexity of O(n^2) because it uses two nested loops to check all pairs of numbers in the list.

class Solution(object):
    def twoSum(self, nums, target):

        seen = {}

        for i in range(len(nums)):
            complement = target - nums[i]
            # check if the complement of the current number exists in the seen dictionary
            # meaning, if it does, we have found the two numbers that add up to the target

            if complement in seen:
                return [seen[complement], i]
            # if the complement is not found, we add the current number and its index to the seen dictionary

            seen[nums[i]] = i

# this solution has a time complexity of O(n) because it uses a single loop to iterate through the list and a dictionary to store the numbers seen so far, allowing for constant time lookups.