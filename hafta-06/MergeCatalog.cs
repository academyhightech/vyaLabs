using System;

public class MergeCatalog {
    public record Entry(int Key, int Pos);
    public record Stats(long Calls, int Peak, int Cells);

    private readonly Entry[] temp;
    private long calls;
    private int peak;

    private MergeCatalog(int length) {
        temp = new Entry[length];
    }

    public static Stats MergeSort(Entry[] records) {
        MergeCatalog run = new MergeCatalog(records.Length);
        run.Sort(records, 0, records.Length, 1);
        return new Stats(run.calls, run.peak, run.temp.Length);
    }

    private void Sort(Entry[] records, int lo, int hi, int depth) {
        calls++;
        peak = Math.Max(peak, depth);
        if (hi - lo <= 1) return;

        int mid = lo + (hi - lo) / 2;
        Sort(records, lo, mid, depth + 1);
        Sort(records, mid, hi, depth + 1);

        int i = lo, j = mid;
        for (int k = lo; k < hi; k++) {
            if (j == hi || (i < mid && records[i].Key <= records[j].Key)) {
                temp[k] = records[i++];
            } else {
                temp[k] = records[j++];
            }
        }
        for (int k = lo; k < hi; k++) {
            records[k] = temp[k];
        }
    }

    public static void Main(string[] args) {
        int[] keys = {41, 12, 73, 30, 41, 18, 90, 5};
        Entry[] catalog = new Entry[keys.Length];
        for (int i = 0; i < keys.Length; i++) {
            catalog[i] = new Entry(keys[i], i);
        }
        Stats s = MergeSort(catalog);
        Console.WriteLine(s.Calls + " " + s.Peak + " " + s.Cells);
        foreach (Entry entry in catalog) {
            Console.WriteLine(entry.Key + "@" + entry.Pos);
        }
    }
}
