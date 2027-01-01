public class RadixSort {
    static long[] sort(Entry[] a, int base) {
        if (base < 2) throw new IllegalArgumentException("base >= 2 required");
        long accesses = 0, moves = 0;
        int largest = 0;
        for (Entry e : a) {
            if (e.key() < 0) throw new IllegalArgumentException("negative key");
            largest = Math.max(largest, e.key());
        }
        Entry[] out = new Entry[a.length];
        for (long exp = 1; largest / exp > 0; exp *= base) {
            int[] count = new int[base];
            for (Entry e : a) {
                count[(int) (e.key() / exp % base)]++;
                accesses++;
            }
            int total = 0;
            for (int digit = 0; digit < base; digit++) {
                int seen = count[digit];
                count[digit] = total;
                total += seen;
                accesses++;
            }
            for (Entry e : a) {
                out[count[(int) (e.key() / exp % base)]++] = e;
                accesses++;
                moves++;
            }
            for (int i = 0; i < a.length; i++) {
                a[i] = out[i];
                moves++;
            }
        }
        return new long[] {accesses, moves};
    }

    public static void main(String[] args) {
        Entry[] a = Entry.sample();
        Entry.show(sort(a, 10), a);
    }
}
