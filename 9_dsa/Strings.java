import java.util.*;

public class Strings{
    public static void main(String args[]){
        // String Declaration : Strings are immutable
        String name = "Anthony";
        String fullname = "Anthony howard stark";
        String sentence = "My name is AK, AKS!";
    
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter your name: ");
        String newName = sc.nextLine();
        System.out.println("Hello there " + newName + ", greetings!");

        System.out.println("Printing characters");
        for(int i=0; i<newName.length(); i++){
            System.out.println(newName.charAt(i));
        }
        
        System.out.println("Comparing characters");
        if(name.compareTo(newName) == 0){
            System.out.println("Strings are equal");
        }else{
            System.out.println("Strings are not equal");
        }

        // Substrings
        System.out.println(name.substring(4));

        return;


    }
}
