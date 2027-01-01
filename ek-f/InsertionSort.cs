public static class InsertionSort {
    public static long[] Sort(Entry[] a) {
        long comparisons = 0, moves = 0;
        for (int i = 1; i < a.Length; i++) {
            Entry item = a[i];
            int j = i;
            while (j > 0) {
                comparisons++;
                if (a[j - 1].Key <= item.Key) break;
                a[j] = a[j - 1];
                moves++;
                j--;
            }
            a[j] = item;
            moves++;
        }
        return new[] {comparisons, moves};
    }

    public static void Main() {
        Entry[] a = Entry.Sample();
        Entry.Show(Sort(a), a);
    }
}
