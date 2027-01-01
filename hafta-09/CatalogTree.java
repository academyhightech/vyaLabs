import java.util.ArrayList;
import java.util.List;

public class CatalogTree {
    private static class Node {
        final int key;
        Node left, right;

        Node(int key) {
            this.key = key;
        }
    }

    private Node root;

    boolean add(int key) {
        if (key <= 0) throw new IllegalArgumentException("key");
        if (root == null) {
            root = new Node(key);
            return true;
        }
        Node node = root;
        while (true) {
            if (key == node.key) return false;
            if (key < node.key) {
                if (node.left == null) {
                    node.left = new Node(key);
                    return true;
                }
                node = node.left;
            } else {
                if (node.right == null) {
                    node.right = new Node(key);
                    return true;
                }
                node = node.right;
            }
        }
    }

    int height() {
        return measure(root);
    }

    private int measure(Node node) {
        if (node == null) return -1;
        return 1 + Math.max(measure(node.left), measure(node.right));
    }

    record Result(List<Integer> keys, int visits) {}

    Result between(int lo, int hi) {
        List<Integer> keys = new ArrayList<>();
        int visits = lo <= hi ? visit(root, lo, hi, keys) : 0;
        return new Result(keys, visits);
    }

    private int visit(Node node, int lo, int hi, List<Integer> keys) {
        if (node == null) return 0;
        int count = 1;
        if (lo < node.key) count += visit(node.left, lo, hi, keys);
        if (lo <= node.key && node.key <= hi) keys.add(node.key);
        if (node.key < hi) count += visit(node.right, lo, hi, keys);
        return count;
    }

    public static void main(String[] args) {
        int[][] orders = {{4, 2, 6, 1, 3, 5, 7}, {1, 2, 3, 4, 5, 6, 7}};
        int[][] bounds = {{1, 7}, {3, 5}, {6, 7}, {1, 1}};
        for (int[] order : orders) {
            var tree = new CatalogTree();
            for (int key : order) tree.add(key);
            System.out.println(tree.height());
            for (int[] pair : bounds) {
                Result result = tree.between(pair[0], pair[1]);
                System.out.print(result.visits());
                for (int key : result.keys()) System.out.print(" " + key);
                System.out.println();
            }
        }
    }
}
