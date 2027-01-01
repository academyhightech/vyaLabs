using System;

public static class RadixSort {
    public static long[] Sort(Entry[] a, int radix) {
        if (radix < 2) throw new ArgumentOutOfRangeException(nameof(radix));
        long accesses = 0, moves = 0;
        int largest = 0;
        foreach (Entry e in a) {
            if (e.Key < 0) throw new ArgumentOutOfRangeException(nameof(a));
            largest = Math.Max(largest, e.Key);
        }
        var result = new Entry[a.Length];
        for (long exp = 1; largest / exp > 0; exp *= radix) {
            var count = new int[radix];
            foreach (Entry e in a) {
                count[(int) (e.Key / exp % radix)]++;
                accesses++;
            }
            int total = 0;
            for (int digit = 0; digit < radix; digit++) {
                int seen = count[digit];
                count[digit] = total;
                total += seen;
                accesses++;
            }
            foreach (Entry e in a) {
                result[count[(int) (e.Key / exp % radix)]++] = e;
                accesses++;
                moves++;
            }
            for (int i = 0; i < a.Length; i++) {
                a[i] = result[i];
                moves++;
            }
        }
        return new[] {accesses, moves};
    }

    public static void Main() {
        Entry[] a = Entry.Sample();
        Entry.Show(Sort(a, 10), a);
    }
}
