from typing import List

def twoSum(nums: List[int], target: int) -> List[int]:
    num_to_i = {}
    for i, num in enumerate(nums):
        complement = target - num
        if complement in num_to_i:
            return [num_to_i[complement], i]
        num_to_i[num] = i
    return []