public class IntroSort {
    static void insertionRange(Entry[] a, int lo, int hi, long[] stats) {
        for (int i = lo + 1; i < hi; i++) {
            Entry item = a[i];
            int j = i;
            while (j > lo) {
                stats[0]++;
                if (a[j - 1].key() <= item.key()) break;
                a[j] = a[j - 1];
                stats[1]++;
                j--;
            }
            a[j] = item;
            stats[1]++;
        }
    }

    static void siftDown(Entry[] a, int lo, int i, int size, long[] stats) {
        Entry item = a[lo + i];
        while (2 * i + 1 < size) {
            int child = 2 * i + 1;
            if (child + 1 < size) {
                stats[0]++;
                if (a[lo + child + 1].key() > a[lo + child].key()) child++;
            }
            stats[0]++;
            if (item.key() >= a[lo + child].key()) break;
            a[lo + i] = a[lo + child];
            stats[1]++;
            i = child;
        }
        a[lo + i] = item;
        stats[1]++;
    }

    static void swap(Entry[] a, int i, int j, long[] stats) {
        Entry held = a[i];
        a[i] = a[j];
        a[j] = held;
        stats[1] += 2;
    }

    static void heapRange(Entry[] a, int lo, int hi, long[] stats) {
        int size = hi - lo;
        for (int i = size / 2 - 1; i >= 0; i--) siftDown(a, lo, i, size, stats);
        for (int end = size - 1; end > 0; end--) {
            swap(a, lo, lo + end, stats);
            siftDown(a, lo, 0, end, stats);
        }
    }

    static void medianToFront(Entry[] a, int lo, int hi, long[] stats) {
        int i = lo, j = lo + (hi - lo) / 2, k = hi - 1, t;
        stats[0]++;
        if (a[j].key() < a[i].key()) { t = i; i = j; j = t; }
        stats[0]++;
        if (a[k].key() < a[j].key()) {
            j = k;
            stats[0]++;
            if (a[j].key() < a[i].key()) j = i;
        }
        if (j != lo) swap(a, lo, j, stats);
    }

    static int partition(Entry[] a, int lo, int hi, long[] stats) {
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
            if (i >= j) return j + 1;
            swap(a, i, j, stats);
        }
    }

    static void sort(Entry[] a, int lo, int hi, int depth, int small, long[] stats) {
        while (hi - lo > small) {
            if (depth == 0) {
                heapRange(a, lo, hi, stats);
                return;
            }
            depth--;
            medianToFront(a, lo, hi, stats);
            int cut = partition(a, lo, hi, stats);
            sort(a, cut, hi, depth, small, stats);
            hi = cut;
        }
        insertionRange(a, lo, hi, stats);
    }

    static long[] sort(Entry[] a, int depthLimit, int small) {
        if (small < 1) throw new IllegalArgumentException("small >= 1 required");
        long[] stats = new long[2];
        if (depthLimit < 0) {
            depthLimit = a.length == 0 ? 0 : 2 * (31 - Integer.numberOfLeadingZeros(a.length));
        }
        sort(a, 0, a.length, depthLimit, small, stats);
        return stats;
    }

    public static void main(String[] args) {
        int[][] choices = {{-1, 16}, {1, 3}};
        for (int[] choice : choices) {
            Entry[] a = Entry.sample();
            Entry.show(sort(a, choice[0], choice[1]), a);
        }
    }
}
