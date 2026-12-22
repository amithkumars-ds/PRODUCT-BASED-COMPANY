import java.util.*;

class Main{
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        
        System.out.print("Enter a: ");
        int a = sc.nextInt();

        System.out.print("Enter b: ");
        int b = sc.nextInt();

        // perform math operations
        int sum = a + b;
        int difference = a - b;
        int product = a * b;
        int dividend = a / b;
        int remainder = a % b;

        // displaying results
        System.out.println("\n");
        System.out.println("Calculation Results");
        System.out.println("Sum: " + sum);
        System.out.println("Difference: " + difference);
        System.out.println("Product: " + product);
        System.out.println("Dividend: " + dividend);
        System.out.println("Remainder: " + remainder);
    }
}
