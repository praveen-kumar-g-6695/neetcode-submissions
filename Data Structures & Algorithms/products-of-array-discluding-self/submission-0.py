class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [nums[0]]
        suffix = deque([nums[-1]])
        size = len(nums)
        for idx in range(1, size):
            bck_idx = size - idx - 1
            prefix.append(prefix[idx-1] * nums[idx])
            suffix.appendleft(suffix[0] * nums[bck_idx])

        result = [0 for _ in range(size)]
        result[0] = suffix[1]
        result[-1] = prefix[-2]

        for idx in range(1, size-1):
            curr_prefix = prefix[idx-1]
            curr_suffix = suffix[idx+1]
            result[idx] = curr_prefix * curr_suffix
        return result
        