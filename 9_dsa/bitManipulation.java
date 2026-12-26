import java.util.*;

public class bitManipulation{
    public static void main(String args[]){
        int n = 5; //0101
        int pos = 2;
        int getBitMask = 1 << pos;

        // get operation
        if((getBitMask & n) == 0){
            System.out.println("bit was zero");
        }else{
            System.out.println("bit was one");
        }

        // set operation
        int setBitMask = 1 << 1; // setting bit at pos=1 to 1
        int setBit = setBitMask | n;
        System.out.println(setBit);

        // clear operation
        int clearBitMask = 1 << 2; // clearing bit at pos=2
        int clearBit = n & ~clearBitMask;
        System.out.println(clearBit);

        // update operation
        int updateBitMask = 1 << 2; // updating bit at pos=2 to 1
        int updateBit = n | updateBitMask;
        System.out.println(updateBit);

        int updateBitMask2 = 1 << 2; // updating bit at pos=2 to 0
        int updateBit2 = n & ~updateBitMask2;
        System.out.println(updateBit2);
    }
}
