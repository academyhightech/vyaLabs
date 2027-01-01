import java.util.ArrayList;
import java.util.List;

public class BucketSort {
    static long[] sort(Entry[] a, int k) {
        long comparisons = 0, moves = 0;
        int n = a.length;
        for (Entry e : a) {
            if (e.key() < 0 || e.key() >= k) throw new IllegalArgumentException("key out of range");
        }
        List<List<Entry>> buckets = new ArrayList<>();
        for (int b = 0; b < n; b++) buckets.add(new ArrayList<>());
        for (Entry e : a) {
            buckets.get((int) ((long) e.key() * n / k)).add(e);
            moves++;
        }
        int i = 0;
        for (List<Entry> bucket : buckets) {
            for (int j = 1; j < bucket.size(); j++) {
                Entry item = bucket.get(j);
                int p = j;
                while (p > 0) {
                    comparisons++;
                    if (bucket.get(p - 1).key() <= item.key()) break;
                    bucket.set(p, bucket.get(p - 1));
                    moves++;
                    p--;
                }
                bucket.set(p, item);
                moves++;
            }
            for (Entry e : bucket) {
                a[i++] = e;
                moves++;
            }
        }
        return new long[] {comparisons, moves};
    }

    public static void main(String[] args) {
        Entry[] a = Entry.sample();
        Entry.show(sort(a, 100), a);
    }
}
