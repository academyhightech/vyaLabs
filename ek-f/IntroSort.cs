using System;
using System.Numerics;

public static class IntroSort {
    static void InsertionRange(Entry[] a, int lo, int hi, long[] stats) {
        for (int i = lo + 1; i < hi; i++) {
            Entry item = a[i];
            int j = i;
            while (j > lo) {
                stats[0]++;
                if (a[j - 1].Key <= item.Key) break;
                a[j] = a[j - 1];
                stats[1]++;
                j--;
            }
            a[j] = item;
            stats[1]++;
        }
    }

    static void SiftDown(Entry[] a, int lo, int i, int size, long[] stats) {
        Entry item = a[lo + i];
        while (2 * i + 1 < size) {
            int child = 2 * i + 1;
            if (child + 1 < size) {
                stats[0]++;
                if (a[lo + child + 1].Key > a[lo + child].Key) child++;
            }
            stats[0]++;
            if (item.Key >= a[lo + child].Key) break;
            a[lo + i] = a[lo + child];
            stats[1]++;
            i = child;
        }
        a[lo + i] = item;
        stats[1]++;
    }

    static void Swap(Entry[] a, int i, int j, long[] stats) {
        (a[i], a[j]) = (a[j], a[i]);
        stats[1] += 2;
    }

    static void HeapRange(Entry[] a, int lo, int hi, long[] stats) {
        int size = hi - lo;
        for (int i = size / 2 - 1; i >= 0; i--) SiftDown(a, lo, i, size, stats);
        for (int end = size - 1; end > 0; end--) {
            Swap(a, lo, lo + end, stats);
            SiftDown(a, lo, 0, end, stats);
        }
    }

    static void MedianToFront(Entry[] a, int lo, int hi, long[] stats) {
        int i = lo, j = lo + (hi - lo) / 2, k = hi - 1;
        stats[0]++;
        if (a[j].Key < a[i].Key) (i, j) = (j, i);
        stats[0]++;
        if (a[k].Key < a[j].Key) {
            j = k;
            stats[0]++;
            if (a[j].Key < a[i].Key) j = i;
        }
        if (j != lo) Swap(a, lo, j, stats);
    }

    static int Partition(Entry[] a, int lo, int hi, long[] stats) {
        int pivot = a[lo].Key;
        int i = lo - 1, j = hi;
        while (true) {
            i++;
            stats[0]++;
            while (a[i].Key < pivot) {
                i++;
                stats[0]++;
            }
            j--;
            stats[0]++;
            while (a[j].Key > pivot) {
                j--;
                stats[0]++;
            }
            if (i >= j) return j + 1;
            Swap(a, i, j, stats);
        }
    }

    static void Sort(Entry[] a, int lo, int hi, int depth, int small, long[] stats) {
        while (hi - lo > small) {
            if (depth == 0) {
                HeapRange(a, lo, hi, stats);
                return;
            }
            depth--;
            MedianToFront(a, lo, hi, stats);
            int cut = Partition(a, lo, hi, stats);
            Sort(a, cut, hi, depth, small, stats);
            hi = cut;
        }
        InsertionRange(a, lo, hi, stats);
    }

    public static long[] Sort(Entry[] a, int depthLimit, int small) {
        if (small < 1) throw new ArgumentOutOfRangeException(nameof(small));
        var stats = new long[2];
        if (depthLimit < 0) {
            depthLimit = a.Length == 0 ? 0 : 2 * BitOperations.Log2((uint) a.Length);
        }
        Sort(a, 0, a.Length, depthLimit, small, stats);
        return stats;
    }

    public static void Main() {
        (int, int)[] choices = {(-1, 16), (1, 3)};
        foreach ((int depthLimit, int small) in choices) {
            Entry[] a = Entry.Sample();
            Entry.Show(Sort(a, depthLimit, small), a);
        }
    }
}
