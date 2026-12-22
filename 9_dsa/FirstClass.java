import java.util.*;

class FirstClass{
    public static void main(String args[]){
        System.out.print("Hello Kumar!");

        for(int i=1; i<6; i++){
            for(int j=1; j<i; j++){
                System.out.print("*");
            }
            System.out.println();
        }

        String name = "Tony Stark";
        int age = 48;
        int a = 5;
        double price = 25.25;
        boolean b = true;

        // taking inputs in Java
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter username: ");
        String userName = sc.nextLine(); // next, nextInt, nextFloat
        System.out.println(userName);

    }
}
