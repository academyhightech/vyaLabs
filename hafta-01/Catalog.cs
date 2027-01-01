using System;

public class Catalog {
    public static int FirstIndex(int[] catalog, int target) {
        for (int index = 0; index < catalog.Length; index++) {
            if (catalog[index] == target) {
                return index;
            }
        }
        return -1;
    }

    public static void Main(string[] args) {
        Console.WriteLine(FirstIndex(new int[]{41, 12, 41, 73}, 41));
    }
}
