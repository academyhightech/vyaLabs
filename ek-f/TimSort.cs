using System;
using System.Collections.Generic;

public static class TimSort {
    public static int MinRunLength(int n, int minMerge) {
        if (minMerge < 2) throw new ArgumentOutOfRangeException(nameof(minMerge));
        int extra = 0;
        while (n >= minMerge) {
            extra |= n & 1;
            n >>= 1;
        }
        return n + extra;
    }

    public static int CountRun(Entry[] a, int lo, int hi, long[] stats) {
        int end = lo + 1;
        if (end == hi) return 1;
        stats[0]++;
        if (a[end].Key < a[lo].Key) {
            end++;
            while (end < hi) {
                stats[0]++;
                if (a[end].Key >= a[end - 1].Key) break;
                end++;
            }
            for (int i = lo, j = end - 1; i < j; i++, j--) {
                (a[i], a[j]) = (a[j], a[i]);
                stats[1] += 2;
            }
        } else {
            end++;
            while (end < hi) {
                stats[0]++;
                if (a[end].Key < a[end - 1].Key) break;
                end++;
            }
        }
        return end - lo;
    }

    public static void BinaryInsertion(Entry[] a, int lo, int hi, int start, long[] stats) {
        for (int i = start; i < hi; i++) {
            Entry item = a[i];
            int left = lo, right = i;
            while (left < right) {
                int mid = (left + right) / 2;
                stats[0]++;
                if (a[mid].Key <= item.Key) left = mid + 1;
                else right = mid;
            }
            for (int j = i; j > left; j--) {
                a[j] = a[j - 1];
                stats[1]++;
            }
            a[left] = item;
            stats[1]++;
        }
    }

    public static void MergeRuns(Entry[] a, int lo, int mid, int hi, long[] stats) {
        Entry[] left = a[lo..mid];
        stats[1] += mid - lo;
        int i = 0, j = mid, k = lo;
        while (i < left.Length && j < hi) {
            stats[0]++;
            if (a[j].Key < left[i].Key) a[k++] = a[j++];
            else a[k++] = left[i++];
            stats[1]++;
        }
        while (i < left.Length) {
            a[k++] = left[i++];
            stats[1]++;
        }
    }

    static void MergeAt(Entry[] a, List<int[]> runs, int n, long[] stats) {
        int[] first = runs[n];
        int[] second = runs[n + 1];
        runs.RemoveAt(n + 1);
        MergeRuns(a, first[0], first[0] + first[1], first[0] + first[1] + second[1], stats);
        first[1] += second[1];
    }

    static void MergeCollapse(Entry[] a, List<int[]> runs, long[] stats) {
        while (runs.Count > 1) {
            int n = runs.Count - 2;
            if ((n > 0 && runs[n - 1][1] <= runs[n][1] + runs[n + 1][1])
                    || (n > 1 && runs[n - 2][1] <= runs[n - 1][1] + runs[n][1])) {
                if (runs[n - 1][1] < runs[n + 1][1]) n--;
            } else if (runs[n][1] > runs[n + 1][1]) {
                break;
            }
            MergeAt(a, runs, n, stats);
        }
    }

    public static long[] Sort(Entry[] a, int minMerge) {
        var stats = new long[2];
        int n = a.Length;
        int minRun = MinRunLength(n, minMerge);
        var runs = new List<int[]>();
        int lo = 0;
        while (lo < n) {
            int length = CountRun(a, lo, n, stats);
            if (length < minRun) {
                int forced = Math.Min(n - lo, minRun);
                BinaryInsertion(a, lo, lo + forced, lo + length, stats);
                length = forced;
            }
            runs.Add(new[] {lo, length});
            MergeCollapse(a, runs, stats);
            lo += length;
        }
        while (runs.Count > 1) {
            int top = runs.Count - 2;
            if (top > 0 && runs[top - 1][1] < runs[top + 1][1]) top--;
            MergeAt(a, runs, top, stats);
        }
        return stats;
    }

    public static void Main() {
        foreach (int minMerge in new[] {32, 2}) {
            Entry[] a = Entry.Sample();
            Entry.Show(Sort(a, minMerge), a);
        }
    }
}
