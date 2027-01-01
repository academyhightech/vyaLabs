public class HeapSort {
    static void siftDown(Entry[] a, int i, int size, long[] stats) {
        Entry item = a[i];
        while (2 * i + 1 < size) {
            int child = 2 * i + 1;
            if (child + 1 < size) {
                stats[0]++;
                if (a[child + 1].key() > a[child].key()) child++;
            }
            stats[0]++;
            if (item.key() >= a[child].key()) break;
            a[i] = a[child];
            stats[1]++;
            i = child;
        }
        a[i] = item;
        stats[1]++;
    }

    static void buildHeap(Entry[] a, long[] stats) {
        for (int i = a.length / 2 - 1; i >= 0; i--) siftDown(a, i, a.length, stats);
    }

    static long[] sort(Entry[] a) {
        long[] stats = new long[2];
        buildHeap(a, stats);
        for (int end = a.length - 1; end > 0; end--) {
            Entry held = a[0];
            a[0] = a[end];
            a[end] = held;
            stats[1] += 2;
            siftDown(a, 0, end, stats);
        }
        return stats;
    }

    public static void main(String[] args) {
        Entry[] a = Entry.sample();
        Entry.show(sort(a), a);
    }
}
