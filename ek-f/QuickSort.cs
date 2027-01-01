public static class QuickSort {
    static void Swap(Entry[] a, int i, int j, long[] stats) {
        (a[i], a[j]) = (a[j], a[i]);
        stats[1] += 2;
    }

    static int ChoosePivot(Entry[] a, int lo, int hi, string rule, long[] stats) {
        if (rule == "last") return hi - 1;
        if (rule == "random") {
            uint x = (uint) stats[2];
            x ^= x << 13;
            x ^= x >> 17;
            x ^= x << 5;
            stats[2] = x;
            return lo + (int) (x % (uint) (hi - lo));
        }
        int i = lo, j = lo + (hi - lo) / 2, k = hi - 1;
        stats[0]++;
        if (a[j].Key < a[i].Key) (i, j) = (j, i);
        stats[0]++;
        if (a[k].Key < a[j].Key) {
            j = k;
            stats[0]++;
            if (a[j].Key < a[i].Key) j = i;
        }
        return j;
    }

    static (int, int) PartitionLomuto(Entry[] a, int lo, int hi, long[] stats) {
        int pivot = a[hi - 1].Key;
        int p = lo;
        for (int j = lo; j < hi - 1; j++) {
            stats[0]++;
            if (a[j].Key <= pivot) Swap(a, p++, j, stats);
        }
        Swap(a, p, hi - 1, stats);
        return (p, p + 1);
    }

    static (int, int) PartitionHoare(Entry[] a, int lo, int hi, long[] stats) {
        int pivot = a[lo].Key;
        int i = lo - 1, j = hi;
        while (true) {
            i++;
            stats[0]++;
            while (a[i].Key < pivot) {
                i++;
                stats[0]++;
            }
            j--;
            stats[0]++;
            while (a[j].Key > pivot) {
                j--;
                stats[0]++;
            }
            if (i >= j) return (j + 1, j + 1);
            Swap(a, i, j, stats);
        }
    }

    static (int, int) PartitionThreeWay(Entry[] a, int lo, int hi, long[] stats) {
        int pivot = a[lo].Key;
        int lt = lo, i = lo + 1, gt = hi;
        while (i < gt) {
            int key = a[i].Key;
            stats[0]++;
            if (key < pivot) {
                Swap(a, lt++, i++, stats);
                continue;
            }
            stats[0]++;
            if (key > pivot) Swap(a, i, --gt, stats);
            else i++;
        }
        return (lt, gt);
    }

    static void Sort(Entry[] a, int lo, int hi, string scheme, string rule, long[] stats) {
        while (hi - lo > 1) {
            int chosen = ChoosePivot(a, lo, hi, rule, stats);
            int home = scheme == "lomuto" ? hi - 1 : lo;
            if (chosen != home) Swap(a, chosen, home, stats);
            (int leftEnd, int rightStart) = scheme switch {
                "lomuto" => PartitionLomuto(a, lo, hi, stats),
                "hoare" => PartitionHoare(a, lo, hi, stats),
                _ => PartitionThreeWay(a, lo, hi, stats),
            };
            if (leftEnd - lo < hi - rightStart) {
                Sort(a, lo, leftEnd, scheme, rule, stats);
                lo = rightStart;
            } else {
                Sort(a, rightStart, hi, scheme, rule, stats);
                hi = leftEnd;
            }
        }
    }

    public static long[] Sort(Entry[] a, string scheme, string rule, int seed) {
        long[] stats = {0, 0, seed};
        Sort(a, 0, a.Length, scheme, rule, stats);
        return stats;
    }

    public static void Main() {
        (string, string)[] choices = {("lomuto", "last"), ("hoare", "median3"), ("three_way", "median3")};
        foreach ((string scheme, string rule) in choices) {
            Entry[] a = Entry.Sample();
            Entry.Show(Sort(a, scheme, rule, 1), a);
        }
    }
}
