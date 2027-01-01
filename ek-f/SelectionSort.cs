public static class SelectionSort {
    public static long[] Sort(Entry[] a) {
        long comparisons = 0, moves = 0;
        for (int i = 0; i < a.Length - 1; i++) {
            int smallest = i;
            for (int j = i + 1; j < a.Length; j++) {
                comparisons++;
                if (a[j].Key < a[smallest].Key) smallest = j;
            }
            if (smallest != i) {
                (a[i], a[smallest]) = (a[smallest], a[i]);
                moves += 2;
            }
        }
        return new[] {comparisons, moves};
    }

    public static void Main() {
        Entry[] a = Entry.Sample();
        Entry.Show(Sort(a), a);
    }
}
