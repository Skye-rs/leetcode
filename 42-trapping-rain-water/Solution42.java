
public class Solution42 {
    // 拆解整体，按列计算，每一列的水量怎么算？
    // 左右两边的最高柱子形成桶的两边，可以储水；于是问题变为怎么找到left_max和right_max
    // 对于每一列而言，储水量就是左右边沿最小值-当前height
    public int trap(int[] height) {
        int ans = 0;
        int left = 0, right = height.length - 1;
        int left_max = 0, right_max = 0;
        while (left < right) {
            left_max = Math.max(left_max, height[left]);
            right_max = Math.max(right_max, height[right]);
            if (left_max < right_max) {
                ans += left_max - height[left];
                left++;
            } else {
                ans += right_max - height[right];
                right--;
            }
        }
        return ans;
    }

    public static void main(String[] args) {
        Solution42 solution = new Solution42();
        int[] height = { 0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1 };
        System.out.println(solution.trap(height));
    }
}
