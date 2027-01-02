"""
1523. Count Odd Numbers in an Interval Range
https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/

Difficulty: Easy
Pattern: Count with a formula
Approach: Math
Time: O(1)
Space: O(1)
"""


class Solution:
    def countOdds(self, low, high):
        """
        :type low: int
        :type high: int
        :rtype: int
        """
        return (high + 1) // 2 - low // 2


def test_solution():
    assert Solution().countOdds(3, 7) == 3
    assert Solution().countOdds(8, 10) == 1
