public class InsertionSort {
    static long[] sort(Entry[] a) {
        long comparisons = 0, moves = 0;
        for (int i = 1; i < a.length; i++) {
            Entry item = a[i];
            int j = i;
            while (j > 0) {
                comparisons++;
                if (a[j - 1].key() <= item.key()) break;
                a[j] = a[j - 1];
                moves++;
                j--;
            }
            a[j] = item;
            moves++;
        }
        return new long[] {comparisons, moves};
    }

    public static void main(String[] args) {
        Entry[] a = Entry.sample();
        Entry.show(sort(a), a);
    }
}
