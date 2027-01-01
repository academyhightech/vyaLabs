public class CountingSort {
    static long[] sort(Entry[] a, int k) {
        long accesses = 0, moves = 0;
        int[] count = new int[k];
        for (Entry e : a) {
            if (e.key() < 0 || e.key() >= k) throw new IllegalArgumentException("key out of range");
            count[e.key()]++;
            accesses++;
        }
        int total = 0;
        for (int value = 0; value < k; value++) {
            int seen = count[value];
            count[value] = total;
            total += seen;
            accesses++;
        }
        Entry[] out = new Entry[a.length];
        for (Entry e : a) {
            out[count[e.key()]++] = e;
            accesses++;
            moves++;
        }
        for (int i = 0; i < a.length; i++) {
            a[i] = out[i];
            moves++;
        }
        return new long[] {accesses, moves};
    }

    public static void main(String[] args) {
        Entry[] a = Entry.sample();
        Entry.show(sort(a, 100), a);
    }
}
