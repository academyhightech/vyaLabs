public class CatalogCost {
    static long[] measure(int[] left, int[] right, int target) {
        long scans = 0, hits = 0;
        for (int book : left) {
            scans++;
            if (book == target) {
                hits++;
            }
        }

        long pairs = 0, matches = 0;
        for (int book : left) {
            for (int other : right) {
                pairs++;
                if (book == other) {
                    matches++;
                }
            }
        }
        return new long[]{scans, hits, pairs, matches};
    }

    public static void main(String[] args) {
        int[] left = {41, 12, 41};
        int[] right = {41, 41, 9};
        long[] result = measure(left, right, 41);
        System.out.printf("%d %d %d %d%n",
            result[0], result[1], result[2], result[3]);
    }
}
