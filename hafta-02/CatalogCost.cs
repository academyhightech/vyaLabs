using System;

public class CatalogCost {
    public static long[] Measure(int[] left, int[] right, int target) {
        long scans = 0, hits = 0;
        foreach (int book in left) {
            scans++;
            if (book == target) {
                hits++;
            }
        }

        long pairs = 0, matches = 0;
        foreach (int book in left) {
            foreach (int other in right) {
                pairs++;
                if (book == other) {
                    matches++;
                }
            }
        }
        return new long[]{scans, hits, pairs, matches};
    }

    public static void Main(string[] args) {
        int[] left = {41, 12, 41};
        int[] right = {41, 41, 9};
        long[] result = Measure(left, right, 41);
        Console.WriteLine("{0} {1} {2} {3}",
            result[0], result[1], result[2], result[3]);
    }
}
