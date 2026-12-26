import java.util.*;

public class stringBuilder{
    public static void reverseString(StringBuilder sb){
        for(int i=0; i<sb.length()/2; i++){
            int front = i;
            int back = sb.length() - 1 - i;

            char frontChar = sb.charAt(front);
            char backChar = sb.charAt(back);

            sb.setCharAt(front, backChar);
            sb.setCharAt(back, frontChar);
        }
        
        System.out.println("Reversed String: " + sb);
        return;
    }

    public static void main(String args[]){
        StringBuilder sb = new StringBuilder("Tony");
        System.out.println(sb);

        // char at index 0
        System.out.println(sb.charAt(0));

        // set character
        sb.setCharAt(0, 'P');
        System.out.println(sb);

        // insert character
        sb.insert(0, "F");
        System.out.println(sb);

        // delete character
        sb.delete(1,2);
        System.out.println(sb);

        // append character in the end
        sb.append("e");
        System.out.println(sb);
        
        // length
        System.out.println("Length of string is: " + sb.length());

        // String Reversal
        reverseString(sb);
        System.out.println(sb.reverse());
    }
}
