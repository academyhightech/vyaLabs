using System.Collections.Generic;

public static class TreeSort {
    sealed class Node {
        public readonly Entry Record;
        public Node Left, Right;

        public Node(Entry record) {
            Record = record;
        }
    }

    public static long[] Sort(Entry[] a) {
        long comparisons = 0, moves = 0;
        Node root = null;
        foreach (Entry record in a) {
            var node = new Node(record);
            if (root == null) {
                root = node;
                continue;
            }
            Node parent = root;
            while (true) {
                comparisons++;
                if (record.Key < parent.Record.Key) {
                    if (parent.Left == null) {
                        parent.Left = node;
                        break;
                    }
                    parent = parent.Left;
                } else {
                    if (parent.Right == null) {
                        parent.Right = node;
                        break;
                    }
                    parent = parent.Right;
                }
            }
        }
        var stack = new Stack<Node>();
        Node next = root;
        int k = 0;
        while (stack.Count > 0 || next != null) {
            while (next != null) {
                stack.Push(next);
                next = next.Left;
            }
            next = stack.Pop();
            a[k++] = next.Record;
            moves++;
            next = next.Right;
        }
        return new[] {comparisons, moves};
    }

    public static void Main() {
        Entry[] a = Entry.Sample();
        Entry.Show(Sort(a), a);
    }
}
