import java.util.ArrayList;
import java.util.StringJoiner;

public class Lab {
    static class Node {
        int key, height = 0;
        Node[] child = new Node[2];
        Node(int x) { key = x; }
    }

    ArrayList<Integer> data = new ArrayList<>(1100);
    ArrayList<ArrayList<Integer>> buckets = table(1361);
    Node root;
    int arrayCmp, hashCmp, treeCmp, shifts, moves, rotations;
    int rangeCmp, sortCmp, sortMoves;
    boolean found;

    static ArrayList<ArrayList<Integer>> table(int n) {
        var rows = new ArrayList<ArrayList<Integer>>();
        for (int i = 0; i < n; i++) rows.add(new ArrayList<Integer>());
        return rows;
    }

    public static int index(int x, int m) {
        return (int)(37L * x % m);
    }
    static int grow(int m) {
        for (int k = 2 * m + 1; ; k += 2) {
            int j = 3;
            while (j <= k / j && k % j != 0) j += 2;
            if (j > k / j) return k;
        }
    }
    ArrayList<Integer> bucket(int x) {
        return buckets.get(index(x, buckets.size()));
    }

    int lower(int x) {
        int lo = 0, hi = data.size();
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            arrayCmp++;
            if (data.get(mid) < x) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }

    static int height(Node p) { return p == null ? -1 : p.height; }

    static void update(Node p) {
        p.height = 1 + Math.max(height(p.child[0]), height(p.child[1]));
    }

    Node rotate(Node p, int side) {
        Node q = p.child[side];
        p.child[side] = q.child[1 - side];
        q.child[1 - side] = p;
        update(p);
        update(q);
        rotations++;
        return q;
    }

    Node visit(Node p, int x, boolean add) {
        if (p == null) return add ? new Node(x) : null;
        treeCmp++;
        if (x == p.key) {
            found = true;
            return p;
        }
        int side = x > p.key ? 1 : 0;
        p.child[side] = visit(p.child[side], x, add);
        if (!add) return p;
        update(p);
        Node q = p.child[side];
        if (height(q) - height(p.child[1 - side]) > 1) {
            if (height(q.child[1 - side]) > height(q.child[side]))
                p.child[side] = rotate(q, 1 - side);
            return rotate(p, side);
        }
        return p;
    }

    void step(int x, boolean add, boolean expected) {
        int i = lower(x);
        if (i < data.size()) arrayCmp++;
        boolean a = i < data.size() && data.get(i) == x;
        boolean b = false;
        for (int y : bucket(x)) {
            hashCmp++;
            if (y == x) {
                b = true;
                break;
            }
        }
        found = false;
        root = visit(root, x, add);
        if (a != expected || b != expected || found != expected)
            throw new IllegalStateException("search");
        if (add && !a) {
            shifts += data.size() - i;
            data.add(i, x);
            if (4L * data.size() > 3L * buckets.size()) {
                var old = buckets;
                buckets = table(grow(old.size()));
                for (var row : old)
                    for (int y : row) {
                        bucket(y).add(y);
                        moves++;
                    }
            }
            bucket(x).add(x);
        }
    }

    void collect(Node p, int lo, int hi, ArrayList<Integer> result) {
        if (p == null) return;
        rangeCmp += 2;
        if (p.key > lo) collect(p.child[0], lo, hi, result);
        if (lo <= p.key && p.key <= hi) result.add(p.key);
        if (p.key < hi) collect(p.child[1], lo, hi, result);
    }

    String report(int searches, int lo, int hi) {
        for (int x = 2; x <= 2000; x += 2) step(x, true, false);
        arrayCmp = hashCmp = treeCmp = shifts = moves = rotations = 0;
        for (int i = 0; i < searches; i++) step(i + 1, false, i % 2 == 1);
        for (int i = 0; i < 100 - searches; i++) step(1001 + 2 * i, true, false);

        int work = arrayCmp;
        arrayCmp = 0;
        var a = new ArrayList<Integer>();
        var b = new ArrayList<Integer>();
        var c = new ArrayList<Integer>();
        for (int i = lower(lo); i < data.size(); i++) {
            arrayCmp++;
            if (data.get(i) > hi) break;
            a.add(data.get(i));
        }
        int scanned = 0;
        for (var row : buckets)
            for (int x : row) {
                scanned++;
                if (lo <= x && x <= hi) b.add(x);
            }
        for (int i = 1; i < b.size(); i++) {
            int x = b.get(i), j = i;
            while (j > 0) {
                sortCmp++;
                if (b.get(j - 1) <= x) break;
                b.set(j, b.get(j - 1));
                sortMoves++;
                j--;
            }
            b.set(j, x);
        }
        collect(root, lo, hi, c);
        if (!a.equals(b) || !a.equals(c)) throw new IllegalStateException("range");
        int[] metrics = {searches, work, shifts, hashCmp, moves, treeCmp, rotations,
                         arrayCmp, buckets.size(), scanned, sortCmp, sortMoves, rangeCmp};
        var line = new StringJoiner(" ");
        for (int v : metrics) line.add(Integer.toString(v));
        for (int v : a) line.add(Integer.toString(v));
        return line.toString();
    }

    public static void main(String[] args) {
        for (int searches : new int[]{90, 10})
            System.out.println(new Lab().report(searches, 990, 1020));
    }
}
