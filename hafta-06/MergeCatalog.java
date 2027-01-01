public class MergeCatalog {
    record Entry(int key, int pos) {}
    record Stats(long calls, int peak, int cells) {}

    private final Entry[] temp;
    private long calls;
    private int peak;

    private MergeCatalog(int length) {
        temp = new Entry[length];
    }

    static Stats mergeSort(Entry[] records) {
        MergeCatalog run = new MergeCatalog(records.length);
        run.sort(records, 0, records.length, 1);
        return new Stats(run.calls, run.peak, run.temp.length);
    }

    private void sort(Entry[] records, int lo, int hi, int depth) {
        calls++;
        peak = Math.max(peak, depth);
        if (hi - lo <= 1) return;

        int mid = lo + (hi - lo) / 2;
        sort(records, lo, mid, depth + 1);
        sort(records, mid, hi, depth + 1);

        int i = lo, j = mid;
        for (int k = lo; k < hi; k++) {
            if (j == hi || (i < mid && records[i].key() <= records[j].key())) {
                temp[k] = records[i++];
            } else {
                temp[k] = records[j++];
            }
        }
        for (int k = lo; k < hi; k++) {
            records[k] = temp[k];
        }
    }

    public static void main(String[] args) {
        int[] keys = {41, 12, 73, 30, 41, 18, 90, 5};
        Entry[] catalog = new Entry[keys.length];
        for (int i = 0; i < keys.length; i++) {
            catalog[i] = new Entry(keys[i], i);
        }
        Stats s = mergeSort(catalog);
        System.out.println(s.calls() + " " + s.peak() + " " + s.cells());
        for (Entry entry : catalog) {
            System.out.println(entry.key() + "@" + entry.pos());
        }
    }
}
