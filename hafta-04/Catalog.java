public class Catalog {
    static class Node {
        final int key;
        Node prev, next;

        Node(int key) {
            this.key = key;
        }
    }

    Node head, tail;

    Node append(int key) {
        Node node = new Node(key);
        node.prev = tail;
        if (tail == null) head = node;
        else tail.next = node;
        tail = node;
        return node;
    }

    Node unlink(Node node) {
        Node left = node.prev, right = node.next;
        if (left == null) head = right;
        else left.next = right;
        if (right == null) tail = left;
        else right.prev = left;
        node.prev = node.next = null;
        return node;
    }

    Node removeFirst(int key) {
        Node node = head;
        while (node != null) {
            if (node.key == key) return unlink(node);
            node = node.next;
        }
        return null;
    }

    public static void main(String[] args) {
        Catalog catalog = new Catalog();
        catalog.append(12);
        Node a = catalog.append(41);
        Node b = catalog.append(41);
        catalog.append(73);
        Node removed = catalog.unlink(b);
        System.out.printf("%d %d%n", removed == b ? 1 : 0,
                          a.next == catalog.tail ? 1 : 0);
        removed = catalog.removeFirst(41);
        System.out.printf("%d %d%n", removed == a ? 1 : 0,
                          catalog.tail.prev == catalog.head ? 1 : 0);
    }
}
