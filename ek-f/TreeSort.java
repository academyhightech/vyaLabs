import java.util.ArrayDeque;

public class TreeSort {
    static final class Node {
        final Entry record;
        Node left, right;

        Node(Entry record) {
            this.record = record;
        }
    }

    static long[] sort(Entry[] a) {
        long comparisons = 0, moves = 0;
        Node root = null;
        for (Entry record : a) {
            Node node = new Node(record);
            if (root == null) {
                root = node;
                continue;
            }
            Node parent = root;
            while (true) {
                comparisons++;
                if (record.key() < parent.record.key()) {
                    if (parent.left == null) {
                        parent.left = node;
                        break;
                    }
                    parent = parent.left;
                } else {
                    if (parent.right == null) {
                        parent.right = node;
                        break;
                    }
                    parent = parent.right;
                }
            }
        }
        ArrayDeque<Node> stack = new ArrayDeque<>();
        Node node = root;
        int k = 0;
        while (!stack.isEmpty() || node != null) {
            while (node != null) {
                stack.push(node);
                node = node.left;
            }
            node = stack.pop();
            a[k++] = node.record;
            moves++;
            node = node.right;
        }
        return new long[] {comparisons, moves};
    }

    public static void main(String[] args) {
        Entry[] a = Entry.sample();
        Entry.show(sort(a), a);
    }
}
