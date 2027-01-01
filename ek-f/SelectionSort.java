public class SelectionSort {
    static long[] sort(Entry[] a) {
        long comparisons = 0, moves = 0;
        for (int i = 0; i < a.length - 1; i++) {
            int smallest = i;
            for (int j = i + 1; j < a.length; j++) {
                comparisons++;
                if (a[j].key() < a[smallest].key()) smallest = j;
            }
            if (smallest != i) {
                Entry held = a[i];
                a[i] = a[smallest];
                a[smallest] = held;
                moves += 2;
            }
        }
        return new long[] {comparisons, moves};
    }

    public static void main(String[] args) {
        Entry[] a = Entry.sample();
        Entry.show(sort(a), a);
    }
}
