import java.util.*;

public class exercise1{
    public static void printAverage(Scanner sc){
        System.out.println("Enter 3 numbers: ");
        int a = sc.nextInt();
        int b = sc.nextInt();
        int c = sc.nextInt();

        float average = (a+b+c)/3.0f;

        System.out.println("Sum of 3 numbers is: "+average);

        return;
    }

    public static void printOddNumbers(Scanner sc){
        System.out.println("Enter n: ");
        int n = sc.nextInt();

        System.out.println("Odd numbers from 1 to "+n+",");
        for(int i=1; i<=n; i++){
            if(i%2!=0){
                System.out.print(i+" ");
            }
        }
        System.out.println();

        return;
    }

    public static void printMaximum(Scanner sc){
        System.out.println("Enter 2 numbers: ");
        int a = sc.nextInt();
        int b = sc.nextInt();

        if(a>b){
            System.out.println("Maximum is: "+a);
        }else{
            System.out.println("Maximum is: "+b);
        }

        return;
    }

    public static void printCircumference(Scanner sc){
        System.out.print("Enter radius of circle: ");
        float radius = sc.nextFloat();

        float circumference = 2 * 3.14f * radius;
        System.out.println("Circumference is: "+circumference);

        return;
    }

    public static void printVotingEligibility(Scanner sc){
        System.out.print("Enter age: ");
        int age = sc.nextInt();

        if(age>18){
            System.out.println("Eligible to vote!");
        }else{
            System.out.println("Not eligible to vote!");
        }

        return;
    }

    public static void infiniteLoop(Scanner sc){
        do{
            System.out.println("Hola!");
        }while(true);
    }

    public static void printStats(Scanner sc){
        int positive_count = 0;
        int negative_count = 0;
        int zeros_count = 0;

        System.out.println("Enter number (type 'q' t stop)");

        while(true){
            String input = sc.next();

            if(input.equalsIgnoreCase("q")){
                break;
            }

            int num = Integer.parseInt(input);
            if(num>0){
                positive_count++;
            }else if(num<0){
                negative_count++;
            }else{
                zeros_count++;
            }
        }

        System.out.println("Data Statistics");
        System.out.println("Positive count: "+positive_count);
        System.out.println("Negative count: "+negative_count);
        System.out.println("Zeros count: "+zeros_count);

        return;
    }

    public static void printExponentiation(Scanner sc){
        System.out.print("Enter base(x): ");
        int x = sc.nextInt();

        System.out.print("Enter exponent(n): ");
        int n = sc.nextInt();
        
        double xN = 1.0;
    
        if(n>0){
            for(int i=1; i<=n; i++){
                xN *= x;
            }
        }else if(n<0){
            if (x==0){
                System.out.println("X^n is undefined cannot be divided by zero!");
            }

            for(int i=1; i<=-n; i++){
                xN *= x;
            }
            
            xN = 1.0/xN;
        }
            

        System.out.println("x^n = "+xN);

        return;
    }

    public static void printFibonacci(Scanner sc){
        System.out.print("Enter n: ");
        int n = sc.nextInt();

        if(n<=0){
            System.out.println("Invalid number: " + n);
            return;
        }

        int first = 0;
        int second = 1;
        
        for(int i=1; i<=n; i++){
            System.out.print(first+" ");
            
            int sum = first+second;
            first = second;
            second = sum;
        }

        return;
    }

    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);

        printAverage(sc);
        printOddNumbers(sc);
        printMaximum(sc);
        printCircumference(sc);
        printVotingEligibility(sc);
        
        infiniteLoop(sc);
        printStats(sc); 
        printExponentiation(sc);
        printFibonacci(sc);

        sc.close();
    }
}
