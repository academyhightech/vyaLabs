using System;
using System.Collections.Generic;

public class CatalogTree {
    private class Node {
        public readonly int key;
        public Node left, right;

        public Node(int key) {
            this.key = key;
        }
    }

    private Node root;

    public bool Add(int key) {
        if (key <= 0) throw new ArgumentException("key");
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

    public int Height() {
        return Measure(root);
    }

    private int Measure(Node node) {
        if (node == null) return -1;
        return 1 + Math.Max(Measure(node.left), Measure(node.right));
    }

    public record Result(List<int> Keys, int Visits);

    public Result Between(int lo, int hi) {
        List<int> keys = new List<int>();
        int visits = lo <= hi ? Visit(root, lo, hi, keys) : 0;
        return new Result(keys, visits);
    }

    private int Visit(Node node, int lo, int hi, List<int> keys) {
        if (node == null) return 0;
        int count = 1;
        if (lo < node.key) count += Visit(node.left, lo, hi, keys);
        if (lo <= node.key && node.key <= hi) keys.Add(node.key);
        if (node.key < hi) count += Visit(node.right, lo, hi, keys);
        return count;
    }

    public static void Main(string[] args) {
        int[][] orders = [[4, 2, 6, 1, 3, 5, 7], [1, 2, 3, 4, 5, 6, 7]];
        int[][] bounds = [[1, 7], [3, 5], [6, 7], [1, 1]];
        foreach (int[] order in orders) {
            var tree = new CatalogTree();
            foreach (int key in order) tree.Add(key);
            Console.WriteLine(tree.Height());
            foreach (int[] pair in bounds) {
                Result result = tree.Between(pair[0], pair[1]);
                Console.Write(result.Visits);
                foreach (int key in result.Keys) Console.Write(" " + key);
                Console.WriteLine();
            }
        }
    }
}
