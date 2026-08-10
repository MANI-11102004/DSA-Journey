public class ProductOfDigit {
    static int product(int n){
        if (n%10 == n){
            return n;
        }
        return (n%10) * product(n/10);
    }
    public static void main(String[] args) {
        int n = 55;
        int ans = product(n);
        System.out.println("Sum of the digits = " + ans);
    }
}
