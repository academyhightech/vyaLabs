public class SortedCatalog {
    private int[] data = new int[1];
    private int size;

    int lowerBound(int key) {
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

    int[] insert(int key) {
        int pos = lowerBound(key);
        int copies = 0, shifts = 0;
        if (size == data.length) {
            int[] larger = new int[Math.multiplyExact(2, size)];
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

    public static void main(String[] args) {
        SortedCatalog catalog = new SortedCatalog();
        for (int key : new int[]{12, 41, 73, 41, 30}) {
            int[] r = catalog.insert(key);
            System.out.printf("%d %d %d%n", r[0], r[1], r[2]);
        }
    }
}
