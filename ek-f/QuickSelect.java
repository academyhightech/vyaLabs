public class QuickSelect {
    static void swap(Entry[] a, int i, int j, long[] stats) {
        Entry held = a[i];
        a[i] = a[j];
        a[j] = held;
        stats[1] += 2;
    }

    static void medianToEnd(Entry[] a, int lo, int hi, long[] stats) {
        int i = lo, j = lo + (hi - lo) / 2, k = hi - 1, t;
        stats[0]++;
        if (a[j].key() < a[i].key()) { t = i; i = j; j = t; }
        stats[0]++;
        if (a[k].key() < a[j].key()) {
            j = k;
            stats[0]++;
            if (a[j].key() < a[i].key()) j = i;
        }
        if (j != hi - 1) swap(a, hi - 1, j, stats);
    }

    static int partition(Entry[] a, int lo, int hi, long[] stats) {
        int pivot = a[hi - 1].key();
        int p = lo;
        for (int j = lo; j < hi - 1; j++) {
            stats[0]++;
            if (a[j].key() <= pivot) swap(a, p++, j, stats);
        }
        swap(a, p, hi - 1, stats);
        return p;
    }

    static long[] select(Entry[] a, int k) {
        if (k < 0 || k >= a.length) throw new IllegalArgumentException("rank out of range");
        long[] stats = new long[2];
        int lo = 0, hi = a.length;
        while (hi - lo > 1) {
            medianToEnd(a, lo, hi, stats);
            int p = partition(a, lo, hi, stats);
            if (k == p) break;
            if (k < p) hi = p;
            else lo = p + 1;
        }
        return stats;
    }

    public static void main(String[] args) {
        Entry[] a = Entry.sample();
        Entry.show(select(a, 3), a);
    }
}
