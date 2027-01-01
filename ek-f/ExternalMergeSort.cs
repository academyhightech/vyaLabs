using System;
using System.Collections.Generic;

public static class ExternalMergeSort {
    public static List<Entry[]> MakeRuns(Entry[] a, int memory, long[] stats) {
        var runs = new List<Entry[]>();
        for (int start = 0; start < a.Length; start += memory) {
            Entry[] chunk = a[start..Math.Min(start + memory, a.Length)];
            for (int i = 1; i < chunk.Length; i++) {
                Entry item = chunk[i];
                int j = i;
                while (j > 0) {
                    stats[0]++;
                    if (chunk[j - 1].Key <= item.Key) break;
                    chunk[j] = chunk[j - 1];
                    j--;
                }
                chunk[j] = item;
            }
            runs.Add(chunk);
            stats[1] += chunk.Length;
        }
        return runs;
    }

    public static Entry[] MergeGroup(List<Entry[]> group, long[] stats) {
        var heads = new int[group.Count];
        var merged = new List<Entry>();
        while (true) {
            int best = -1;
            for (int r = 0; r < group.Count; r++) {
                if (heads[r] == group[r].Length) continue;
                if (best < 0) {
                    best = r;
                    continue;
                }
                stats[0]++;
                if (group[r][heads[r]].Key < group[best][heads[best]].Key) best = r;
            }
            if (best < 0) return merged.ToArray();
            merged.Add(group[best][heads[best]++]);
        }
    }

    public static List<Entry[]> MergePass(List<Entry[]> runs, int ways, long[] stats) {
        var merged = new List<Entry[]>();
        for (int start = 0; start < runs.Count; start += ways) {
            List<Entry[]> group = runs.GetRange(start, Math.Min(ways, runs.Count - start));
            if (group.Count == 1) {
                merged.Add(group[0]);
                continue;
            }
            Entry[] result = MergeGroup(group, stats);
            merged.Add(result);
            stats[1] += result.Length;
        }
        return merged;
    }

    public static long[] Sort(Entry[] a, int memory, int ways) {
        if (memory < 1 || ways < 2) throw new ArgumentOutOfRangeException(nameof(memory));
        var stats = new long[2];
        List<Entry[]> runs = MakeRuns(a, memory, stats);
        while (runs.Count > 1) runs = MergePass(runs, ways, stats);
        if (runs.Count > 0) Array.Copy(runs[0], a, a.Length);
        return stats;
    }

    public static void Main() {
        Entry[] a = Entry.Sample();
        Entry.Show(Sort(a, 3, 2), a);
    }
}
