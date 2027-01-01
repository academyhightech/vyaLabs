using System;
using System.Collections.Generic;

public static class BucketSort {
    public static long[] Sort(Entry[] a, int k) {
        long comparisons = 0, moves = 0;
        int n = a.Length;
        foreach (Entry e in a) {
            if (e.Key < 0 || e.Key >= k) throw new ArgumentOutOfRangeException(nameof(a));
        }
        var buckets = new List<Entry>[n];
        for (int b = 0; b < n; b++) buckets[b] = new List<Entry>();
        foreach (Entry e in a) {
            buckets[(int) ((long) e.Key * n / k)].Add(e);
            moves++;
        }
        int i = 0;
        foreach (List<Entry> bucket in buckets) {
            for (int j = 1; j < bucket.Count; j++) {
                Entry item = bucket[j];
                int p = j;
                while (p > 0) {
                    comparisons++;
                    if (bucket[p - 1].Key <= item.Key) break;
                    bucket[p] = bucket[p - 1];
                    moves++;
                    p--;
                }
                bucket[p] = item;
                moves++;
            }
            foreach (Entry e in bucket) {
                a[i++] = e;
                moves++;
            }
        }
        return new[] {comparisons, moves};
    }

    public static void Main() {
        Entry[] a = Entry.Sample();
        Entry.Show(Sort(a, 100), a);
    }
}
