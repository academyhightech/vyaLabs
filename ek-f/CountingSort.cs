using System;

public static class CountingSort {
    public static long[] Sort(Entry[] a, int k) {
        long accesses = 0, moves = 0;
        var count = new int[k];
        foreach (Entry e in a) {
            if (e.Key < 0 || e.Key >= k) throw new ArgumentOutOfRangeException(nameof(a));
            count[e.Key]++;
            accesses++;
        }
        int total = 0;
        for (int value = 0; value < k; value++) {
            int seen = count[value];
            count[value] = total;
            total += seen;
            accesses++;
        }
        var result = new Entry[a.Length];
        foreach (Entry e in a) {
            result[count[e.Key]++] = e;
            accesses++;
            moves++;
        }
        for (int i = 0; i < a.Length; i++) {
            a[i] = result[i];
            moves++;
        }
        return new[] {accesses, moves};
    }

    public static void Main() {
        Entry[] a = Entry.Sample();
        Entry.Show(Sort(a, 100), a);
    }
}
