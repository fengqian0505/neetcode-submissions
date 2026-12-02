class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0

        count = 0

        intervals.sort()
        prev_end = intervals[0][1]
        for i in range(1, len(intervals), 1):
            if intervals[i][0]< prev_end:
                count += 1
                prev_end = min(intervals[i][1], prev_end)
            else:
                prev_end = intervals[i][1]

        return count