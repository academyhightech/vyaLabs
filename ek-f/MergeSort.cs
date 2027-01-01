public static class MergeSort {
    public static void Merge(Entry[] a, Entry[] temp, int lo, int mid, int hi, long[] stats) {
        int i = lo, j = mid;
        for (int k = lo; k < hi; k++) {
            if (i < mid && j < hi) stats[0]++;
            if (j == hi || (i < mid && a[i].Key <= a[j].Key)) temp[k] = a[i++];
            else temp[k] = a[j++];
        }
        for (int k = lo; k < hi; k++) a[k] = temp[k];
        stats[1] += 2L * (hi - lo);
    }

    static void Sort(Entry[] a, Entry[] temp, int lo, int hi, long[] stats) {
        if (hi - lo < 2) return;
        int mid = lo + (hi - lo) / 2;
        Sort(a, temp, lo, mid, stats);
        Sort(a, temp, mid, hi, stats);
        Merge(a, temp, lo, mid, hi, stats);
    }

    public static long[] Sort(Entry[] a) {
        var stats = new long[2];
        Sort(a, new Entry[a.Length], 0, a.Length, stats);
        return stats;
    }

    public static void Main() {
        Entry[] a = Entry.Sample();
        Entry.Show(Sort(a), a);
    }
}
