class Fabinocci{
    public static int calculateFibonacci(int n) {
        // Base cases: returns 0 for n=0, and 1 for n=1
        if (n <= 1) {
            return n;
        }
        return calculateFibonacci(n - 1) + calculateFibonacci(n - 2);
    }

    public static void main(String[] args) {
        int count = 10;
        
        System.out.println("Fibonacci Series up to " + count + " terms:");
        for (int i = 0; i < count; i++) {
            System.out.print(calculateFibonacci(i) + " ");
        }
    }
}