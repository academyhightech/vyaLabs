using System;

public static class QuickSelect {
    static void Swap(Entry[] a, int i, int j, long[] stats) {
        (a[i], a[j]) = (a[j], a[i]);
        stats[1] += 2;
    }

    static void MedianToEnd(Entry[] a, int lo, int hi, long[] stats) {
        int i = lo, j = lo + (hi - lo) / 2, k = hi - 1;
        stats[0]++;
        if (a[j].Key < a[i].Key) (i, j) = (j, i);
        stats[0]++;
        if (a[k].Key < a[j].Key) {
            j = k;
            stats[0]++;
            if (a[j].Key < a[i].Key) j = i;
        }
        if (j != hi - 1) Swap(a, hi - 1, j, stats);
    }

    static int Partition(Entry[] a, int lo, int hi, long[] stats) {
        int pivot = a[hi - 1].Key;
        int p = lo;
        for (int j = lo; j < hi - 1; j++) {
            stats[0]++;
            if (a[j].Key <= pivot) Swap(a, p++, j, stats);
        }
        Swap(a, p, hi - 1, stats);
        return p;
    }

    public static long[] Select(Entry[] a, int k) {
        if (k < 0 || k >= a.Length) throw new ArgumentOutOfRangeException(nameof(k));
        var stats = new long[2];
        int lo = 0, hi = a.Length;
        while (hi - lo > 1) {
            MedianToEnd(a, lo, hi, stats);
            int p = Partition(a, lo, hi, stats);
            if (k == p) break;
            if (k < p) hi = p;
            else lo = p + 1;
        }
        return stats;
    }

    public static void Main() {
        Entry[] a = Entry.Sample();
        Entry.Show(Select(a, 3), a);
    }
}
