
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        my_set = set()
        slow=0
        fast=0
        max_len=0
        while fast<len(s):
            while s[fast] in my_set:
                my_set.remove(s[slow])
                slow+=1
            my_set.add(s[fast])
            max_len=max(max_len, len(my_set))
            fast+=1
        return max_len

