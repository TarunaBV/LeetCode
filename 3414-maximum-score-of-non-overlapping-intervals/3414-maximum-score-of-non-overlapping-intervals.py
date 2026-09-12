from bisect import bisect_left

class Solution:

    def maximumWeight(self, intervals: List[List[int]]) -> List[int]:

        n = len(intervals)

        for i, inter in enumerate(intervals):

            inter.append(i)

        intervals = sorted(intervals, key=lambda x: x[1])

        prev, ends = [], [intr[1] for intr in intervals]

        for i, intr in enumerate(intervals):

            l = intr[0]

            j = bisect_left(ends, l, 0, i)

            prev.append(j - 1)

        dp = [[(0, []) for _ in range(n + 1)] for _ in range(5)]

        for k in range(1, 5):

            for i in range(1, n + 1):

                can1 = dp[k][i - 1]

                intr = intervals[i - 1]

                w, org_idx, p = intr[2], intr[3], prev[i - 1]

                can2_scr = w + dp[k - 1][p + 1][0]

                can2_idx = sorted(dp[k - 1][p + 1][1] + [org_idx])

                can2 = (can2_scr, can2_idx)

                if can1[0] > can2[0]:

                    dp[k][i] = can1

                elif can2[0] > can1[0]:

                    dp[k][i] = can2

                else:

                    idx1 = sorted(can1[1])

                    idx2 = sorted(can2[1])

                    if idx1 < idx2:

                        dp[k][i] = (can1[0], idx1)

                    else:

                        dp[k][i] = (can2[0], idx2)

        bst = (0, [])

        for k in range(5):

            scr, idx = dp[k][n]

            idx = sorted(idx)

            if scr > bst[0]:

                bst = (scr, idx)

            elif scr == bst[0] and idx < bst[1]:

                bst = (scr, idx)

        return bst[1]