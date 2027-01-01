using System;

public class SortedCatalog {
    private int[] data = new int[1];
    private int size;

    public int LowerBound(int key) {
        int lo = 0, hi = size;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            if (data[mid] < key) {
                lo = mid + 1;
            } else {
                hi = mid;
            }
        }
        return lo;
    }

    public int[] Insert(int key) {
        int pos = LowerBound(key);
        int copies = 0, shifts = 0;
        if (size == data.Length) {
            int[] larger = new int[checked(2 * size)];
            for (int i = 0; i < size; i++) {
                larger[i] = data[i];
                copies++;
            }
            data = larger;
        }

        for (int i = size; i > pos; i--) {
            data[i] = data[i - 1];
            shifts++;
        }
        data[pos] = key;
        size++;
        return new int[]{pos, copies, shifts};
    }

    public static void Main(string[] args) {
        SortedCatalog catalog = new SortedCatalog();
        foreach (int key in new int[]{12, 41, 73, 41, 30}) {
            int[] r = catalog.Insert(key);
            Console.WriteLine("{0} {1} {2}", r[0], r[1], r[2]);
        }
    }
}
