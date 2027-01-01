public class QuickSort {
    static void swap(Entry[] a, int i, int j, long[] stats) {
        Entry held = a[i];
        a[i] = a[j];
        a[j] = held;
        stats[1] += 2;
    }

    static int choosePivot(Entry[] a, int lo, int hi, String rule, long[] stats) {
        if (rule.equals("last")) return hi - 1;
        if (rule.equals("random")) {
            int x = (int) stats[2];
            x ^= x << 13;
            x ^= x >>> 17;
            x ^= x << 5;
            stats[2] = x & 0xFFFFFFFFL;
            return lo + (int) (stats[2] % (hi - lo));
        }
        int i = lo, j = lo + (hi - lo) / 2, k = hi - 1, t;
        stats[0]++;
        if (a[j].key() < a[i].key()) { t = i; i = j; j = t; }
        stats[0]++;
        if (a[k].key() < a[j].key()) {
            j = k;
            stats[0]++;
            if (a[j].key() < a[i].key()) j = i;
        }
        return j;
    }

    static int[] partitionLomuto(Entry[] a, int lo, int hi, long[] stats) {
        int pivot = a[hi - 1].key();
        int p = lo;
        for (int j = lo; j < hi - 1; j++) {
            stats[0]++;
            if (a[j].key() <= pivot) swap(a, p++, j, stats);
        }
        swap(a, p, hi - 1, stats);
        return new int[] {p, p + 1};
    }

    static int[] partitionHoare(Entry[] a, int lo, int hi, long[] stats) {
        int pivot = a[lo].key();
        int i = lo - 1, j = hi;
        while (true) {
            i++;
            stats[0]++;
            while (a[i].key() < pivot) {
                i++;
                stats[0]++;
            }
            j--;
            stats[0]++;
            while (a[j].key() > pivot) {
                j--;
                stats[0]++;
            }
            if (i >= j) return new int[] {j + 1, j + 1};
            swap(a, i, j, stats);
        }
    }

    static int[] partitionThreeWay(Entry[] a, int lo, int hi, long[] stats) {
        int pivot = a[lo].key();
        int lt = lo, i = lo + 1, gt = hi;
        while (i < gt) {
            int key = a[i].key();
            stats[0]++;
            if (key < pivot) {
                swap(a, lt++, i++, stats);
                continue;
            }
            stats[0]++;
            if (key > pivot) swap(a, i, --gt, stats);
            else i++;
        }
        return new int[] {lt, gt};
    }

    static void sort(Entry[] a, int lo, int hi, String scheme, String rule, long[] stats) {
        while (hi - lo > 1) {
            int chosen = choosePivot(a, lo, hi, rule, stats);
            int home = scheme.equals("lomuto") ? hi - 1 : lo;
            if (chosen != home) swap(a, chosen, home, stats);
            int[] cut = switch (scheme) {
                case "lomuto" -> partitionLomuto(a, lo, hi, stats);
                case "hoare" -> partitionHoare(a, lo, hi, stats);
                default -> partitionThreeWay(a, lo, hi, stats);
            };
            if (cut[0] - lo < hi - cut[1]) {
                sort(a, lo, cut[0], scheme, rule, stats);
                lo = cut[1];
            } else {
                sort(a, cut[1], hi, scheme, rule, stats);
                hi = cut[0];
            }
        }
    }

    static long[] sort(Entry[] a, String scheme, String rule, int seed) {
        long[] stats = {0, 0, seed};
        sort(a, 0, a.length, scheme, rule, stats);
        return stats;
    }

    public static void main(String[] args) {
        String[][] choices = {{"lomuto", "last"}, {"hoare", "median3"}, {"three_way", "median3"}};
        for (String[] choice : choices) {
            Entry[] a = Entry.sample();
            Entry.show(sort(a, choice[0], choice[1], 1), a);
        }
    }
}
