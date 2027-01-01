using System;
using System.Collections.Generic;
using System.Linq;

public class Lab {
    class Node {
        public int key, height = 0;
        public Node[] child = new Node[2];
        public Node(int x) { key = x; }
    }

    List<int> data = new List<int>(1100);
    List<List<int>> buckets = Table(1361);
    Node root;
    int arrayCmp, hashCmp, treeCmp, shifts, moves, rotations;
    int rangeCmp, sortCmp, sortMoves;
    bool found;

    static List<List<int>> Table(int n) {
        var rows = new List<List<int>>();
        for (int i = 0; i < n; i++) rows.Add(new List<int>());
        return rows;
    }

    public static int Index(int x, int m) {
        return (int)(37L * x % m);
    }
    static int grow(int m) {
        for (int k = 2 * m + 1; ; k += 2) {
            int j = 3;
            while (j <= k / j && k % j != 0) j += 2;
            if (j > k / j) return k;
        }
    }
    List<int> Bucket(int x) {
        return buckets[Index(x, buckets.Count)];
    }

    int Lower(int x) {
        int lo = 0, hi = data.Count;
        while (lo < hi) {
            int mid = lo + (hi - lo) / 2;
            arrayCmp++;
            if (data[mid] < x) lo = mid + 1;
            else hi = mid;
        }
        return lo;
    }

    static int Height(Node p) { return p == null ? -1 : p.height; }

    static void Update(Node p) {
        p.height = 1 + Math.Max(Height(p.child[0]), Height(p.child[1]));
    }

    Node Rotate(Node p, int side) {
        Node q = p.child[side];
        p.child[side] = q.child[1 - side];
        q.child[1 - side] = p;
        Update(p);
        Update(q);
        rotations++;
        return q;
    }

    Node Visit(Node p, int x, bool add) {
        if (p == null) return add ? new Node(x) : null;
        treeCmp++;
        if (x == p.key) {
            found = true;
            return p;
        }
        int side = x > p.key ? 1 : 0;
        p.child[side] = Visit(p.child[side], x, add);
        if (!add) return p;
        Update(p);
        Node q = p.child[side];
        if (Height(q) - Height(p.child[1 - side]) > 1) {
            if (Height(q.child[1 - side]) > Height(q.child[side]))
                p.child[side] = Rotate(q, 1 - side);
            return Rotate(p, side);
        }
        return p;
    }

    void Step(int x, bool add, bool expected) {
        int i = Lower(x);
        if (i < data.Count) arrayCmp++;
        bool a = i < data.Count && data[i] == x;
        bool b = false;
        foreach (int y in Bucket(x)) {
            hashCmp++;
            if (y == x) {
                b = true;
                break;
            }
        }
        found = false;
        root = Visit(root, x, add);
        if (a != expected || b != expected || found != expected)
            throw new InvalidOperationException("search");
        if (add && !a) {
            shifts += data.Count - i;
            data.Insert(i, x);
            if (4L * data.Count > 3L * buckets.Count) {
                var old = buckets;
                buckets = Table(grow(old.Count));
                foreach (var row in old)
                    foreach (int y in row) {
                        Bucket(y).Add(y);
                        moves++;
                    }
            }
            Bucket(x).Add(x);
        }
    }

    void Collect(Node p, int lo, int hi, List<int> result) {
        if (p == null) return;
        rangeCmp += 2;
        if (p.key > lo) Collect(p.child[0], lo, hi, result);
        if (lo <= p.key && p.key <= hi) result.Add(p.key);
        if (p.key < hi) Collect(p.child[1], lo, hi, result);
    }

    public string Report(int searches, int lo, int hi) {
        for (int x = 2; x <= 2000; x += 2) Step(x, true, false);
        arrayCmp = hashCmp = treeCmp = shifts = moves = rotations = 0;
        for (int i = 0; i < searches; i++) Step(i + 1, false, i % 2 == 1);
        for (int i = 0; i < 100 - searches; i++) Step(1001 + 2 * i, true, false);

        int work = arrayCmp;
        arrayCmp = 0;
        var a = new List<int>();
        var b = new List<int>();
        var c = new List<int>();
        for (int i = Lower(lo); i < data.Count; i++) {
            arrayCmp++;
            if (data[i] > hi) break;
            a.Add(data[i]);
        }
        int scanned = 0;
        foreach (var row in buckets)
            foreach (int x in row) {
                scanned++;
                if (lo <= x && x <= hi) b.Add(x);
            }
        for (int i = 1; i < b.Count; i++) {
            int x = b[i], j = i;
            while (j > 0) {
                sortCmp++;
                if (b[j - 1] <= x) break;
                b[j] = b[j - 1];
                sortMoves++;
                j--;
            }
            b[j] = x;
        }
        Collect(root, lo, hi, c);
        if (!a.SequenceEqual(b) || !a.SequenceEqual(c)) throw new InvalidOperationException("range");
        int[] metrics = {searches, work, shifts, hashCmp, moves, treeCmp, rotations,
                         arrayCmp, buckets.Count, scanned, sortCmp, sortMoves, rangeCmp};
        return string.Join(" ", metrics.Concat(a));
    }

    public static void Main() {
        foreach (int searches in new int[]{90, 10})
            Console.WriteLine(new Lab().Report(searches, 990, 1020));
    }
}
