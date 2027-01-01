public class MergeSort {
    static void merge(Entry[] a, Entry[] temp, int lo, int mid, int hi, long[] stats) {
        int i = lo, j = mid;
        for (int k = lo; k < hi; k++) {
            if (i < mid && j < hi) stats[0]++;
            if (j == hi || (i < mid && a[i].key() <= a[j].key())) temp[k] = a[i++];
            else temp[k] = a[j++];
        }
        for (int k = lo; k < hi; k++) a[k] = temp[k];
        stats[1] += 2L * (hi - lo);
    }

    static void sort(Entry[] a, Entry[] temp, int lo, int hi, long[] stats) {
        if (hi - lo < 2) return;
        int mid = lo + (hi - lo) / 2;
        sort(a, temp, lo, mid, stats);
        sort(a, temp, mid, hi, stats);
        merge(a, temp, lo, mid, hi, stats);
    }

    static long[] sort(Entry[] a) {
        long[] stats = new long[2];
        sort(a, new Entry[a.length], 0, a.length, stats);
        return stats;
    }

    public static void main(String[] args) {
        Entry[] a = Entry.sample();
        Entry.show(sort(a), a);
    }
}
