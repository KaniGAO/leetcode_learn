from typing import List

class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        read=0
        write=0
        my_set=set()
        output=0
        while read<len(nums):
            if nums[read] in my_set:
                read+=1
            else:
                my_set.add(nums[read])
                nums[write]=nums[read]
                write+=1
                output+=1
                read+=1
        
        return output
            