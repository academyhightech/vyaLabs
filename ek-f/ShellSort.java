import java.util.ArrayList;
import java.util.List;

public class ShellSort {
    static List<Integer> shellGaps(int n) {
        List<Integer> gaps = new ArrayList<>();
        for (int gap = n / 2; gap > 0; gap /= 2) gaps.add(gap);
        return gaps;
    }

    static List<Integer> ciuraGaps(int n) {
        List<Integer> all = new ArrayList<>(List.of(1, 4, 10, 23, 57, 132, 301, 701));
        while (all.getLast() * 9 / 4 < n) all.add(all.getLast() * 9 / 4);
        List<Integer> gaps = new ArrayList<>();
        for (int gap : all.reversed()) if (gap < n || gap == 1) gaps.add(gap);
        return gaps;
    }

    static long[] sort(Entry[] a, List<Integer> gaps) {
        for (int gap : gaps) if (gap < 1) throw new IllegalArgumentException("gaps must be positive");
        long comparisons = 0, moves = 0;
        for (int gap : gaps) {
            for (int i = gap; i < a.length; i++) {
                Entry item = a[i];
                int j = i;
                while (j >= gap) {
                    comparisons++;
                    if (a[j - gap].key() <= item.key()) break;
                    a[j] = a[j - gap];
                    moves++;
                    j -= gap;
                }
                a[j] = item;
                moves++;
            }
        }
        return new long[] {comparisons, moves};
    }

    public static void main(String[] args) {
        Entry[] a = Entry.sample();
        Entry.show(sort(a, shellGaps(a.length)), a);
    }
}
