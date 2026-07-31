class Solution:
    def getWinner(self, arr: List[int], k: int) -> int:
        n = len(arr)
        cnt = 0

        for i in range(1, n):
            if arr[0] > arr[i]:
                cnt += 1
            else:
                arr[0] = arr[i]
                cnt = 1
            
            if cnt == k:
                break

        return arr[0]