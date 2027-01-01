using System;
using System.Collections.Generic;

public static class ShellSort {
    public static List<int> ShellGaps(int n) {
        var gaps = new List<int>();
        for (int gap = n / 2; gap > 0; gap /= 2) gaps.Add(gap);
        return gaps;
    }

    public static List<int> CiuraGaps(int n) {
        var all = new List<int> {1, 4, 10, 23, 57, 132, 301, 701};
        while (all[^1] * 9 / 4 < n) all.Add(all[^1] * 9 / 4);
        var gaps = new List<int>();
        for (int i = all.Count - 1; i >= 0; i--) {
            if (all[i] < n || all[i] == 1) gaps.Add(all[i]);
        }
        return gaps;
    }

    public static long[] Sort(Entry[] a, List<int> gaps) {
        foreach (int gap in gaps) {
            if (gap < 1) throw new ArgumentOutOfRangeException(nameof(gaps));
        }
        long comparisons = 0, moves = 0;
        foreach (int gap in gaps) {
            for (int i = gap; i < a.Length; i++) {
                Entry item = a[i];
                int j = i;
                while (j >= gap) {
                    comparisons++;
                    if (a[j - gap].Key <= item.Key) break;
                    a[j] = a[j - gap];
                    moves++;
                    j -= gap;
                }
                a[j] = item;
                moves++;
            }
        }
        return new[] {comparisons, moves};
    }

    public static void Main() {
        Entry[] a = Entry.Sample();
        Entry.Show(Sort(a, ShellGaps(a.Length)), a);
    }
}
