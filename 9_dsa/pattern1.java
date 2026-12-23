/*
 * Decompiled with CFR 0.152.
 */
public class pattern1 {
    public static void main(String[] stringArray) {
        int n;
        int n2;
        int n3;
        int n4;
        int n5;
        System.out.println("Pattern 1: Solid Rectangle\n");
        for (n5 = 0; n5 < 4; ++n5) {
            System.out.println("* * * * *");
        }
        System.out.println("Pattern 2: Hollow Rectangle\n");
        n5 = 4;
        int n6 = 5;
        for (n4 = 1; n4 <= n5; ++n4) {
            for (n3 = 1; n3 <= n6; ++n3) {
                if (n4 == 1 || n3 == 1 || n4 == n5 || n3 == n6) {
                    System.out.print("* ");
                    continue;
                }
                System.out.print("  ");
            }
            System.out.println();
        }
        System.out.println("Pattern 3: Half Pyramid\n");
        for (n4 = 1; n4 <= n5; ++n4) {
            for (n3 = 1; n3 <= n4; ++n3) {
                System.out.print("* ");
            }
            System.out.println();
        }
        System.out.println("Pattern 4: Inverted Half Pyramid\n");
        for (n4 = 1; n4 <= n5; ++n4) {
            for (n3 = 1; n3 <= n5; ++n3) {
                if (n4 + n3 > 5) continue;
                System.out.print("* ");
            }
            System.out.println();
        }
        System.out.println("Pattern 5: Inverted Half Pyramid(Rotated by 180deg)\n");
        for (n4 = 1; n4 <= n5; ++n4) {
            for (n3 = 1; n3 <= n5; ++n3) {
                if (n4 + n3 >= 5) {
                    System.out.print("* ");
                    continue;
                }
                System.out.print("  ");
            }
            System.out.println();
        }
        System.out.println("Pattern 6: Half Pyramid with Numbers\n");
        for (n4 = 1; n4 <= 5; ++n4) {
            for (n3 = 1; n3 <= n4; ++n3) {
                System.out.print(n3 + " ");
            }
            System.out.println();
        }
        System.out.println("Pattern 7: Inverted Half Pyramid with Numbers\n");
        for (n4 = 1; n4 <= 5; ++n4) {
            for (n3 = 1; n3 <= 5; ++n3) {
                if (n4 + n3 > 6) continue;
                System.out.print(n3 + " ");
            }
            System.out.println();
        }
        System.out.println("Pattern 8: Floyd's Triangle\n");
        n4 = 1;
        for (n3 = 1; n3 <= 5; ++n3) {
            for (n2 = 1; n2 <= n3; ++n2) {
                System.out.print(n4 + " ");
                ++n4;
            }
            System.out.println();
        }
        System.out.println("Pattern 9: 0-1 Triangle\n");
        for (n3 = 1; n3 <= 5; ++n3) {
            for (n2 = 1; n2 <= n3; ++n2) {
                if ((n3 + n2) % 2 == 0) {
                    System.out.print("1 ");
                    continue;
                }
                System.out.print("0 ");
            }
            System.out.println();
        }
        System.out.println("Pattern 10: Butterfly Pattern");
        for (n3 = 1; n3 <= n5; ++n3) {
            for (n2 = 1; n2 <= n3; ++n2) {
                System.out.print("* ");
            }
            n2 = 2 * (n5 - n3);
            for (n = 1; n <= n2; ++n) {
                System.out.print("  ");
            }
            for (n = 1; n <= n3; ++n) {
                System.out.print("* ");
            }
            System.out.println();
        }
        for (n3 = n5; n3 >= 1; --n3) {
            for (n2 = 1; n2 <= n3; ++n2) {
                System.out.print("* ");
            }
            n2 = 2 * (n5 - n3);
            for (n = 1; n <= n2; ++n) {
                System.out.print("  ");
            }
            for (n = 1; n <= n3; ++n) {
                System.out.print("* ");
            }
            System.out.println();
        }
        System.out.println("Pattern 11: Solid Rhombus");
        for (n3 = 1; n3 <= 4; ++n3) {
            for (n2 = 1; n2 <= 5 - n3; ++n2) {
                System.out.print("  ");
            }
            for (n2 = 1; n2 <= 5; ++n2) {
                System.out.print("* ");
            }
            System.out.println();
        }
    }
}
