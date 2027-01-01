import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class ExternalMergeSort {
    static List<Entry[]> makeRuns(Entry[] a, int memory, long[] stats) {
        List<Entry[]> runs = new ArrayList<>();
        for (int start = 0; start < a.length; start += memory) {
            Entry[] chunk = Arrays.copyOfRange(a, start, Math.min(start + memory, a.length));
            for (int i = 1; i < chunk.length; i++) {
                Entry item = chunk[i];
                int j = i;
                while (j > 0) {
                    stats[0]++;
                    if (chunk[j - 1].key() <= item.key()) break;
                    chunk[j] = chunk[j - 1];
                    j--;
                }
                chunk[j] = item;
            }
            runs.add(chunk);
            stats[1] += chunk.length;
        }
        return runs;
    }

    static Entry[] mergeGroup(List<Entry[]> group, long[] stats) {
        int[] heads = new int[group.size()];
        List<Entry> out = new ArrayList<>();
        while (true) {
            int best = -1;
            for (int r = 0; r < group.size(); r++) {
                if (heads[r] == group.get(r).length) continue;
                if (best < 0) {
                    best = r;
                    continue;
                }
                stats[0]++;
                if (group.get(r)[heads[r]].key() < group.get(best)[heads[best]].key()) best = r;
            }
            if (best < 0) return out.toArray(new Entry[0]);
            out.add(group.get(best)[heads[best]++]);
        }
    }

    static List<Entry[]> mergePass(List<Entry[]> runs, int ways, long[] stats) {
        List<Entry[]> merged = new ArrayList<>();
        for (int start = 0; start < runs.size(); start += ways) {
            List<Entry[]> group = runs.subList(start, Math.min(start + ways, runs.size()));
            if (group.size() == 1) {
                merged.add(group.get(0));
                continue;
            }
            Entry[] out = mergeGroup(group, stats);
            merged.add(out);
            stats[1] += out.length;
        }
        return merged;
    }

    static long[] sort(Entry[] a, int memory, int ways) {
        if (memory < 1 || ways < 2) throw new IllegalArgumentException("memory >= 1 and ways >= 2 required");
        long[] stats = new long[2];
        List<Entry[]> runs = makeRuns(a, memory, stats);
        while (runs.size() > 1) runs = mergePass(runs, ways, stats);
        if (!runs.isEmpty()) System.arraycopy(runs.get(0), 0, a, 0, a.length);
        return stats;
    }

    public static void main(String[] args) {
        Entry[] a = Entry.sample();
        Entry.show(sort(a, 3, 2), a);
    }
}
