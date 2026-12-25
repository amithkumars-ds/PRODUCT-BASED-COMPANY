import java.util.*;

public class arrays2D{
    public static void numberFinder(int[][] array, int num){
        System.out.println("Looking for " + num + " in array");
        for(int i=0; i<array.length; i++){
            for(int j=0; j<array[0].length; j++){
                if(array[i][j] == num){
                    System.out.println(num + " found at " + i + "," + j);
                    return;
                }
            }
        }

        System.out.println(num + " not found in array");
        return;
    }

    public static void main(String args[]){
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter number of rows: ");
        int rows = sc.nextInt();

        System.out.print("Enter number of columns: ");
        int cols = sc.nextInt();

        int[][] testArray = new int[rows][cols];

        System.out.println("Enter integers for array");
        for(int i=0; i<rows; i++){
            for(int j=0; j<cols; j++){
                int value_ij = sc.nextInt();
                testArray[i][j] = value_ij;
            }
        }

        System.out.println("Array filled with values");
        for(int i=0; i<rows; i++){
            for(int j=0; j<cols; j++){
                System.out.print(testArray[i][j] + " ");
            }
            System.out.println();
        }

        numberFinder(testArray, 12);
        

        return;
    }
}
