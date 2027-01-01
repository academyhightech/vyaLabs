using System;
using System.Linq;

public class SortCatalog {
    public record Entry(int Key, int Pos);

    public static long Insertion(Entry[] a) {
        long count = 0;
        for (int i = 1; i < a.Length; i++) {
            Entry item = a[i];
            int j = i;
            while (j > 0) {
                count++;
                if (a[j - 1].Key <= item.Key) break;
                a[j] = a[j - 1];
                j--;
            }
            a[j] = item;
        }
        return count;
    }

    public static long MergeSort(Entry[] a, Entry[] temp, int lo, int hi) {
        if (hi - lo < 2) return 0;
        int mid = lo + (hi - lo) / 2;
        long count = MergeSort(a, temp, lo, mid) + MergeSort(a, temp, mid, hi);
        int i = lo, j = mid;
        for (int k = lo; k < hi; k++) {
            if (i < mid && j < hi) count++;
            if (j == hi || (i < mid && a[i].Key <= a[j].Key)) {
                temp[k] = a[i++];
            } else {
                temp[k] = a[j++];
            }
        }
        for (int k = lo; k < hi; k++) a[k] = temp[k];
        return count;
    }

    public static void Swap(Entry[] a, int i, int j) {
        Entry item = a[i];
        a[i] = a[j];
        a[j] = item;
    }

    public static long QuickSort(Entry[] a, int lo, int hi) {
        if (hi - lo < 2) return 0;
        int pivot = a[hi - 1].Key;
        int p = lo;
        for (int j = lo; j < hi - 1; j++) {
            if (a[j].Key <= pivot) Swap(a, p++, j);
        }
        Swap(a, p, hi - 1);
        long left = QuickSort(a, lo, p);
        long right = QuickSort(a, p + 1, hi);
        return hi - lo - 1L + left + right;
    }

    public static void Main(string[] args) {
        int[] keys = {2, 2, 1};
        Entry[] input = new Entry[keys.Length];
        for (int i = 0; i < keys.Length; i++) input[i] = new Entry(keys[i], i);
        for (int method = 0; method < 3; method++) {
            Entry[] a = input.ToArray();
            long count = method switch {
                0 => Insertion(a),
                1 => MergeSort(a, new Entry[a.Length], 0, a.Length),
                _ => QuickSort(a, 0, a.Length),
            };
            Console.Write(count);
            foreach (Entry e in a) Console.Write(" " + e.Key + "@" + e.Pos);
            Console.WriteLine();
        }
    }
}
