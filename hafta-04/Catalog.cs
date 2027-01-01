using System;

public class Catalog {
    public class Node {
        public readonly int key;
        public Node prev, next;

        public Node(int key) {
            this.key = key;
        }
    }

    public Node head, tail;

    public Node Append(int key) {
        Node node = new Node(key);
        node.prev = tail;
        if (tail == null) head = node;
        else tail.next = node;
        tail = node;
        return node;
    }

    public Node Unlink(Node node) {
        Node left = node.prev, right = node.next;
        if (left == null) head = right;
        else left.next = right;
        if (right == null) tail = left;
        else right.prev = left;
        node.prev = node.next = null;
        return node;
    }

    public Node RemoveFirst(int key) {
        Node node = head;
        while (node != null) {
            if (node.key == key) return Unlink(node);
            node = node.next;
        }
        return null;
    }

    public static void Main(string[] args) {
        Catalog catalog = new Catalog();
        catalog.Append(12);
        Node a = catalog.Append(41);
        Node b = catalog.Append(41);
        catalog.Append(73);
        Node removed = catalog.Unlink(b);
        Console.WriteLine("{0} {1}", removed == b ? 1 : 0,
                          a.next == catalog.tail ? 1 : 0);
        removed = catalog.RemoveFirst(41);
        Console.WriteLine("{0} {1}", removed == a ? 1 : 0,
                          catalog.tail.prev == catalog.head ? 1 : 0);
    }
}
