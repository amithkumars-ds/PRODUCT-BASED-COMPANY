import java.util.*;

public class functions2{
    public static int add(int a, int b){
        return a+b;
    }

    public static int calculateProd(int a, int b){
        int prod = a*b;
        return prod;
    }

    public static int calculateFactorial(int n){
        int factorial = 1;
        for(int i=1; i<=n; i++){
            factorial *= i;
        }

        return factorial;
    }

    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter a: ");
        int a = sc.nextInt();

        System.out.print("Enter b: ");
        int b = sc.nextInt();

        int resultSum = add(a, b);
        int resultProd = calculateProd(a, b);
        int factorial = calculateFactorial(a);

        System.out.println("Sum of "+a+" and "+b+" is: "+resultSum);
        System.out.println("Product of "+a+" and "+b+" is: "+resultProd);
        System.out.println("Factorial of " + a + " is: " + factorial);
    }
}
