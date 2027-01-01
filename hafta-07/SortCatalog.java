public class SortCatalog {
    record Entry(int key, int pos) {}

    static long insertion(Entry[] a) {
        long count = 0;
        for (int i = 1; i < a.length; i++) {
            Entry item = a[i];
            int j = i;
            while (j > 0) {
                count++;
                if (a[j - 1].key() <= item.key()) break;
                a[j] = a[j - 1];
                j--;
            }
            a[j] = item;
        }
        return count;
    }

    static long mergeSort(Entry[] a, Entry[] temp, int lo, int hi) {
        if (hi - lo < 2) return 0;
        int mid = lo + (hi - lo) / 2;
        long count = mergeSort(a, temp, lo, mid) + mergeSort(a, temp, mid, hi);
        int i = lo, j = mid;
        for (int k = lo; k < hi; k++) {
            if (i < mid && j < hi) count++;
            if (j == hi || (i < mid && a[i].key() <= a[j].key())) {
                temp[k] = a[i++];
            } else {
                temp[k] = a[j++];
            }
        }
        for (int k = lo; k < hi; k++) a[k] = temp[k];
        return count;
    }

    static void swap(Entry[] a, int i, int j) {
        Entry item = a[i];
        a[i] = a[j];
        a[j] = item;
    }

    static long quickSort(Entry[] a, int lo, int hi) {
        if (hi - lo < 2) return 0;
        int pivot = a[hi - 1].key();
        int p = lo;
        for (int j = lo; j < hi - 1; j++) {
            if (a[j].key() <= pivot) swap(a, p++, j);
        }
        swap(a, p, hi - 1);
        long left = quickSort(a, lo, p);
        long right = quickSort(a, p + 1, hi);
        return hi - lo - 1L + left + right;
    }

    public static void main(String[] args) {
        int[] keys = {2, 2, 1};
        Entry[] input = new Entry[keys.length];
        for (int i = 0; i < keys.length; i++) input[i] = new Entry(keys[i], i);
        for (int method = 0; method < 3; method++) {
            Entry[] a = input.clone();
            long count = switch (method) {
                case 0 -> insertion(a);
                case 1 -> mergeSort(a, new Entry[a.length], 0, a.length);
                default -> quickSort(a, 0, a.length);
            };
            System.out.print(count);
            for (Entry e : a) System.out.print(" " + e.key() + "@" + e.pos());
            System.out.println();
        }
    }
}
