public static class HeapSort {
    public static void SiftDown(Entry[] a, int i, int size, long[] stats) {
        Entry item = a[i];
        while (2 * i + 1 < size) {
            int child = 2 * i + 1;
            if (child + 1 < size) {
                stats[0]++;
                if (a[child + 1].Key > a[child].Key) child++;
            }
            stats[0]++;
            if (item.Key >= a[child].Key) break;
            a[i] = a[child];
            stats[1]++;
            i = child;
        }
        a[i] = item;
        stats[1]++;
    }

    public static void BuildHeap(Entry[] a, long[] stats) {
        for (int i = a.Length / 2 - 1; i >= 0; i--) SiftDown(a, i, a.Length, stats);
    }

    public static long[] Sort(Entry[] a) {
        var stats = new long[2];
        BuildHeap(a, stats);
        for (int end = a.Length - 1; end > 0; end--) {
            (a[0], a[end]) = (a[end], a[0]);
            stats[1] += 2;
            SiftDown(a, 0, end, stats);
        }
        return stats;
    }

    public static void Main() {
        Entry[] a = Entry.Sample();
        Entry.Show(Sort(a), a);
    }
}
