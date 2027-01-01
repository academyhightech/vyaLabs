using System;

public class HashCatalog {
    public class Node {
        public readonly int key;
        public Node next;

        public Node(int key, Node next) {
            this.key = key;
            this.next = next;
        }
    }

    public record Search(bool Found, int Count);

    private readonly Node[] heads;
    private int size;

    public HashCatalog(int m) {
        if (m <= 0) throw new ArgumentException("capacity");
        heads = new Node[m];
    }

    public int Size() {
        return size;
    }

    private int Bucket(int key) {
        if (key <= 0) throw new ArgumentException("key");
        return key % heads.Length;
    }

    public Search Find(int key) {
        Node node = heads[Bucket(key)];
        int count = 0;
        while (node != null) {
            count++;
            if (node.key == key) return new Search(true, count);
            node = node.next;
        }
        return new Search(false, count);
    }

    public bool Add(int key) {
        if (Find(key).Found) return false;
        int i = Bucket(key);
        heads[i] = new Node(key, heads[i]);
        size++;
        return true;
    }

    public bool Remove(int key) {
        int i = Bucket(key);
        Node prev = null;
        Node node = heads[i];
        while (node != null) {
            if (node.key == key) {
                if (prev == null) heads[i] = node.next;
                else prev.next = node.next;
                size--;
                return true;
            }
            prev = node;
            node = node.next;
        }
        return false;
    }

    public static void Main(string[] args) {
        var catalog = new HashCatalog(5);
        catalog.Add(1);
        catalog.Add(6);
        catalog.Remove(6);
        foreach (int key in new int[]{1, 6}) {
            Search result = catalog.Find(key);
            Console.WriteLine(key + " " + (result.Found ? 1 : 0) + " " + result.Count);
        }

        foreach (int step in new int[]{1, 5}) {
            foreach (int n in new int[]{1, 5, 10}) {
                var table = new HashCatalog(5);
                for (int i = 0; i < n; i++) table.Add(1 + step * i);
                long hits = 0, misses = 0;
                for (int i = 0; i < n; i++) hits += table.Find(1 + step * i).Count;
                for (int k = 51; k <= 55; k++) misses += table.Find(k).Count;
                Console.WriteLine("{0} {1} {2} {3} {4}", step, table.Size(), hits,
                                  misses, table.Find(51).Count);
            }
        }
    }
}
