# The guess API is already defined for you.
# @param num, your guess
# @return -1 if num is higher than the picked number
#          1 if num is lower than the picked number
#          otherwise return 0
# def guess(num: int) -> int:

class Solution:
    def guessNumber(self, n: int) -> int:
        low = 1
        high = n

        while low <= high:
            #mid = high - (high  - low) // 2
            mid = (high + low) // 2

            print('high: ', high, '    low: ', low, '    mid: ', mid)

            status = guess(mid)
            print('status: ', status)
            if status > 0:
                low = mid + 1
            elif status < 0:
                high = mid - 1
            else:
                return mid
            
        return -1
