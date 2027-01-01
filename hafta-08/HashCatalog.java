public class HashCatalog {
    static class Node {
        final int key;
        Node next;

        Node(int key, Node next) {
            this.key = key;
            this.next = next;
        }
    }

    record Search(boolean found, int count) {}

    private final Node[] heads;
    private int size;

    HashCatalog(int m) {
        if (m <= 0) throw new IllegalArgumentException("capacity");
        heads = new Node[m];
    }

    int size() {
        return size;
    }

    private int bucket(int key) {
        if (key <= 0) throw new IllegalArgumentException("key");
        return key % heads.length;
    }

    Search find(int key) {
        Node node = heads[bucket(key)];
        int count = 0;
        while (node != null) {
            count++;
            if (node.key == key) return new Search(true, count);
            node = node.next;
        }
        return new Search(false, count);
    }

    boolean add(int key) {
        if (find(key).found()) return false;
        int i = bucket(key);
        heads[i] = new Node(key, heads[i]);
        size++;
        return true;
    }

    boolean remove(int key) {
        int i = bucket(key);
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

    public static void main(String[] args) {
        var catalog = new HashCatalog(5);
        catalog.add(1);
        catalog.add(6);
        catalog.remove(6);
        for (int key : new int[]{1, 6}) {
            Search result = catalog.find(key);
            System.out.println(key + " " + (result.found() ? 1 : 0) + " " + result.count());
        }

        for (int step : new int[]{1, 5}) {
            for (int n : new int[]{1, 5, 10}) {
                var table = new HashCatalog(5);
                for (int i = 0; i < n; i++) table.add(1 + step * i);
                long hits = 0, misses = 0;
                for (int i = 0; i < n; i++) hits += table.find(1 + step * i).count();
                for (int k = 51; k <= 55; k++) misses += table.find(k).count();
                System.out.printf("%d %d %d %d %d%n", step, table.size(), hits,
                                  misses, table.find(51).count());
            }
        }
    }
}
