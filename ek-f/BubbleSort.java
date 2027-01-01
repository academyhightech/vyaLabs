public class BubbleSort {
    static long[] sort(Entry[] a) {
        long comparisons = 0, moves = 0;
        int last = a.length - 1;
        while (last > 0) {
            boolean swapped = false;
            for (int j = 0; j < last; j++) {
                comparisons++;
                if (a[j].key() > a[j + 1].key()) {
                    Entry held = a[j];
                    a[j] = a[j + 1];
                    a[j + 1] = held;
                    moves += 2;
                    swapped = true;
                }
            }
            if (!swapped) break;
            last--;
        }
        return new long[] {comparisons, moves};
    }

    public static void main(String[] args) {
        Entry[] a = Entry.sample();
        Entry.show(sort(a), a);
    }
}
