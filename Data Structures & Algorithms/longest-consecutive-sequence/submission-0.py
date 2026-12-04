class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        nums_set = set(nums)
        longest = 0

        seen = set()

        for num in nums_set:
            if (num-1) in nums_set:
                continue

            length = 1
            while (num+length) in nums_set:
                length += 1
            
            longest = max(longest, length)

        return longest
