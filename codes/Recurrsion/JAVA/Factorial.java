import java.util.Scanner;

public class Factorial {
    static int fact(int n){
        if (n<=1){
            return 1;
        }
        return n*fact(n-1);
    }
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter Positive Number to Find Factorial: ");
        int fact = sc.nextInt();
        System.out.println(fact(fact));
        sc.close();
    }
}
