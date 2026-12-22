import java.util.*;

public class Loops{
    public static void main(String args[]){
        // for loop
        int sum = 0;
        for(int i=0; i<10; i++){
            sum += i;
        }
        System.out.println("Sum: " + sum);

        // while loop
        int i = 5;
        while(i>0){
            System.out.println("Hi");
            i--;
        }

        // do-while loop
        int j = 5;
        do{
            System.out.println("do");
            j--;
        }while(j>0);
        


    }
}
