public class BinarySearch {
    public static int recursiveSearch(int[] arr, int target, int low, int high) {
        // Base Case: Target is not present
        if (low > high) {
            return -1;
        }

        int mid = low + (high - low) / 2;

        // Base Case: Target found
        if (arr[mid] == target) {
            return mid;
        }

        // Recursive paths
        if (arr[mid] > target) {
            return recursiveSearch(arr, target, low, mid - 1); // Left half
        } else {
            return recursiveSearch(arr, target, mid + 1, high); // Right half
        }
    }

    public static void main(String[] args) {
        int[] nums = {2, 5, 8, 12, 16, 23, 38, 56, 72, 91};
        int target = 23;
        int result = recursiveSearch(nums, target, 0, nums.length - 1);
        System.out.println("Element found at index: " + result); // Output: 5
    }
}
