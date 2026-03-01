/*
 * @lc app=leetcode.cn id=69 lang=java
 *
 * [69] x 的平方根 
 */

// @lc code=start
class Solution {
    // 解一 二分法
    // public int mySqrt(int x) {
    // int left = 0, right = x;
    // while (left <= right) {
    // int mid = left + (right - left) / 2;
    // long tmp = (long) mid * mid;
    // if (tmp == x) {
    // return mid;
    // }else if (tmp < x) {
    // left = mid+1;
    // } else if (tmp > x) {
    // right = mid - 1;
    // }
    // }
    // return left - 1;
    // }

    // 解二 牛顿迭代法
    public int mySqrt(int x) {
        if (x == 0) {
            return 0;
        }
        double x0 = x;
       while (true) {
         double xi = (x0 + x/2 / x0) / 2;
         if (Math.abs(xi - x0) < 1e-7) {
             break;
         }
         x0 = xi;
       }
        return (int) x0;
    }
}
// @lc code=end
