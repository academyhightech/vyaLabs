import java.util.ArrayList;
import java.util.List;

public class Avl {
    static class Node {
        final int key;
        Node left, right;
        int height;

        Node(int key) {
            this.key = key;
        }
    }

    static int height(Node node) {
        return node == null ? -1 : node.height;
    }

    static void update(Node node) {
        node.height = 1 + Math.max(height(node.left), height(node.right));
    }

    static int balance(Node node) {
        return height(node.left) - height(node.right);
    }

    static Node right(Node x, StringBuilder trace) {
        Node y = x.left;
        x.left = y.right;
        y.right = x;
        update(x);
        update(y);
        trace.append('R');
        return y;
    }

    static Node left(Node x, StringBuilder trace) {
        Node y = x.right;
        x.right = y.left;
        y.left = x;
        update(x);
        update(y);
        trace.append('L');
        return y;
    }

    static Node insert(Node node, int key, StringBuilder trace) {
        if (node == null) return new Node(key);
        if (key < node.key) node.left = insert(node.left, key, trace);
        else if (key > node.key) node.right = insert(node.right, key, trace);
        else return node;

        update(node);
        if (balance(node) > 1) {
            if (balance(node.left) < 0) node.left = left(node.left, trace);
            return right(node, trace);
        }
        if (balance(node) < -1) {
            if (balance(node.right) > 0) node.right = right(node.right, trace);
            return left(node, trace);
        }
        return node;
    }

    static void inorder(Node node, List<Integer> out) {
        if (node == null) return;
        inorder(node.left, out);
        out.add(node.key);
        inorder(node.right, out);
    }

    public static void main(String[] args) {
        int[][] orders = {{30, 20, 10}, {30, 10, 20}, {10, 20, 30}, {10, 30, 20}};
        for (int[] keys : orders) {
            Node root = null;
            var trace = new StringBuilder();
            var out = new ArrayList<Integer>();
            for (int key : keys) root = insert(root, key, trace);
            inorder(root, out);
            System.out.println(trace + " " + root.key + " " + height(root)
                               + " " + balance(root) + " " + out);
        }
    }
}
