/*
 * Decompiled with CFR 0.152.
 */
import java.util.Scanner;

public class functions {
    public static void printMyName(String string) {
        System.out.println("Hello " + string);
    }

    public static void main(String[] stringArray) {
        Scanner scanner = new Scanner(System.in);
        System.out.print("Enter your name: ");
        String string = scanner.next();
        functions.printMyName(string);
    }
}
