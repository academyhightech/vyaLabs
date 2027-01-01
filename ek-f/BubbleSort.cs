public static class BubbleSort {
    public static long[] Sort(Entry[] a) {
        long comparisons = 0, moves = 0;
        int last = a.Length - 1;
        while (last > 0) {
            bool swapped = false;
            for (int j = 0; j < last; j++) {
                comparisons++;
                if (a[j].Key > a[j + 1].Key) {
                    (a[j], a[j + 1]) = (a[j + 1], a[j]);
                    moves += 2;
                    swapped = true;
                }
            }
            if (!swapped) break;
            last--;
        }
        return new[] {comparisons, moves};
    }

    public static void Main() {
        Entry[] a = Entry.Sample();
        Entry.Show(Sort(a), a);
    }
}
