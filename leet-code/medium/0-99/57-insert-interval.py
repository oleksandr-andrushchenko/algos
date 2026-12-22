# You are given an array of non-overlapping intervals intervals where intervals[i] = [starti, endi] represent the start
# and the end of the ith interval and intervals is sorted in ascending order by starti. You are also given an interval
# newInterval = [start, end] that represents the start and end of another interval.
#
# Two intervals are considered overlapping if they share at least one point.
#
# Insert newInterval into intervals such that intervals is still sorted in ascending order by starti and intervals still
# does not have any overlapping intervals (merge overlapping intervals if necessary).
#
# Return intervals after the insertion.
#
# Note that you don't need to modify intervals in-place. You can make a new array and return it.

class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        result = []
        start, end = newInterval
        i = 0
        n = len(intervals)

        # Add intervals before newInterval
        while i < n and intervals[i][1] < start:
            result.append(intervals[i])
            i += 1

        # Merge overlapping intervals
        while i < n and intervals[i][0] <= end:
            start = min(start, intervals[i][0])
            end = max(end, intervals[i][1])
            i += 1

        result.append([start, end])

        # Add remaining intervals
        while i < n:
            result.append(intervals[i])
            i += 1

        return result
