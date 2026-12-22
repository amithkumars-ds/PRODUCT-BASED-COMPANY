import java.util.*;

public class Conditions{
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter citizen age: ");
        int age = sc.nextInt();

        if(age>60 && age < 100){
            System.out.println("Senior citizen, eligible!");
        }else if(age>=18){
            System.out.println("Eligible for voting");
        }else{
            System.out.println("Not eligible!");
        }

        sc.close();
    }
}
