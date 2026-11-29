'''

[5,7,7,8,8,10]
l = 0, r = 5-> mid = 2 -> 8==target


'''

class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        def find_boundary(search_for_first):
            left = 0
            right = len(nums) - 1
            found_index = -1

            while left <= right:
                mid = (left + right) // 2
                if nums[mid] == target:
                    found_index = mid          # save it, but keep going
                    if search_for_first:
                        right = mid - 1        # look for an earlier one
                    else:
                        left = mid + 1         # look for a later one
                elif nums[mid] < target:
                    left = mid + 1
                else:
                    right = mid - 1

            return found_index

        return [find_boundary(True), find_boundary(False)]