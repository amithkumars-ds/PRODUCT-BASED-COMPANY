import java.util.*;

public class arrays{
    public static void numberFinder(int[] marks, int num){
        System.out.println("Checking for " + num + " in array");
        for(int i=0; i<marks.length; i++){
            if(marks[i] == num){
                System.out.println(num + " found at index: " + i);
                return;
            }
        }
        System.out.println(num + " not found in array!");

        return;

    }
    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter array size: ");
        int n = sc.nextInt();

        int[] marks = new int[n];
        for(int i=0; i<n; i++){
            marks[i] = sc.nextInt();
        }

        for(int i=0; i<n; i++){
            System.out.print(marks[i]+" ");
        }

        System.out.println();

        String grades[] = {"A", "A", "B"};
        for(int i=0; i<grades.length; i++){
            System.out.print(grades[i]+" ");
        }

        System.out.println();

        numberFinder(marks, 94);

        return;
        
    }
}
