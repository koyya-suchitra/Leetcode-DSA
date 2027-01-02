digits = {'0', '1', '2', '3', '4', '5', '6', '7', '8', '9'}
class Solution:
    def secondHighest(self, s: str) -> int:
        d = sorted(set(s) & digits)          
        return int(d[-2]) if len(d) > 1 else -1