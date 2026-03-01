/*
 * @lc app=leetcode.cn id=34 lang=java
 *
 * [34] 在排序数组中查找元素的第一个和最后一个位置
 */

// @lc code=start
class Solution {
    public int[] searchRange(int[] nums, int target) {
        int first = binarySearch(nums, target, true);
        int last = binarySearch(nums, target, false);
        return new int[] { first, last };
    }

    public int binarySearch(int[] nums, int target, boolean lower) {
        int left = 0, right = nums.length, index = -1;

        while (left < right) {
            int mid = left + ((right - left) / 2);
            if (nums[mid] == target) {
                index = mid;
                if (lower) { //在左区间查找起点
                    right = mid;
                } else { //在右区间查找终点
                    left = mid + 1;
                }
            } else if (nums[mid] > target) {
                right = mid;
            } else if (nums[mid] < target) {
                left = mid + 1;
            }
        }
        return index; // -1 means not found
    }
}
// @lc code=end
