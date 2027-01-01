import java.util.ArrayList;
import java.util.Arrays;
import java.util.List;

public class TimSort {
    static int minRunLength(int n, int minMerge) {
        if (minMerge < 2) throw new IllegalArgumentException("minMerge >= 2 required");
        int extra = 0;
        while (n >= minMerge) {
            extra |= n & 1;
            n >>= 1;
        }
        return n + extra;
    }

    static int countRun(Entry[] a, int lo, int hi, long[] stats) {
        int end = lo + 1;
        if (end == hi) return 1;
        stats[0]++;
        if (a[end].key() < a[lo].key()) {
            end++;
            while (end < hi) {
                stats[0]++;
                if (a[end].key() >= a[end - 1].key()) break;
                end++;
            }
            for (int i = lo, j = end - 1; i < j; i++, j--) {
                Entry held = a[i];
                a[i] = a[j];
                a[j] = held;
                stats[1] += 2;
            }
        } else {
            end++;
            while (end < hi) {
                stats[0]++;
                if (a[end].key() < a[end - 1].key()) break;
                end++;
            }
        }
        return end - lo;
    }

    static void binaryInsertion(Entry[] a, int lo, int hi, int start, long[] stats) {
        for (int i = start; i < hi; i++) {
            Entry item = a[i];
            int left = lo, right = i;
            while (left < right) {
                int mid = (left + right) / 2;
                stats[0]++;
                if (a[mid].key() <= item.key()) left = mid + 1;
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

    static void mergeRuns(Entry[] a, int lo, int mid, int hi, long[] stats) {
        Entry[] left = Arrays.copyOfRange(a, lo, mid);
        stats[1] += mid - lo;
        int i = 0, j = mid, k = lo;
        while (i < left.length && j < hi) {
            stats[0]++;
            if (a[j].key() < left[i].key()) a[k++] = a[j++];
            else a[k++] = left[i++];
            stats[1]++;
        }
        while (i < left.length) {
            a[k++] = left[i++];
            stats[1]++;
        }
    }

    static void mergeAt(Entry[] a, List<int[]> runs, int n, long[] stats) {
        int[] first = runs.get(n);
        int[] second = runs.remove(n + 1);
        mergeRuns(a, first[0], first[0] + first[1], first[0] + first[1] + second[1], stats);
        first[1] += second[1];
    }

    static void mergeCollapse(Entry[] a, List<int[]> runs, long[] stats) {
        while (runs.size() > 1) {
            int n = runs.size() - 2;
            if ((n > 0 && runs.get(n - 1)[1] <= runs.get(n)[1] + runs.get(n + 1)[1])
                    || (n > 1 && runs.get(n - 2)[1] <= runs.get(n - 1)[1] + runs.get(n)[1])) {
                if (runs.get(n - 1)[1] < runs.get(n + 1)[1]) n--;
            } else if (runs.get(n)[1] > runs.get(n + 1)[1]) {
                break;
            }
            mergeAt(a, runs, n, stats);
        }
    }

    static long[] sort(Entry[] a, int minMerge) {
        long[] stats = new long[2];
        int n = a.length;
        int minRun = minRunLength(n, minMerge);
        List<int[]> runs = new ArrayList<>();
        int lo = 0;
        while (lo < n) {
            int length = countRun(a, lo, n, stats);
            if (length < minRun) {
                int forced = Math.min(n - lo, minRun);
                binaryInsertion(a, lo, lo + forced, lo + length, stats);
                length = forced;
            }
            runs.add(new int[] {lo, length});
            mergeCollapse(a, runs, stats);
            lo += length;
        }
        while (runs.size() > 1) {
            int top = runs.size() - 2;
            if (top > 0 && runs.get(top - 1)[1] < runs.get(top + 1)[1]) top--;
            mergeAt(a, runs, top, stats);
        }
        return stats;
    }

    public static void main(String[] args) {
        for (int minMerge : new int[] {32, 2}) {
            Entry[] a = Entry.sample();
            Entry.show(sort(a, minMerge), a);
        }
    }
}
