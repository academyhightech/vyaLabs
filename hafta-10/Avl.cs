using System;
using System.Collections.Generic;
using System.Text;

public class Avl {
    public class Node {
        public readonly int key;
        public Node left, right;
        public int height;

        public Node(int key) {
            this.key = key;
        }
    }

    public static int Height(Node node) {
        return node == null ? -1 : node.height;
    }

    public static void Update(Node node) {
        node.height = 1 + Math.Max(Height(node.left), Height(node.right));
    }

    public static int Balance(Node node) {
        return Height(node.left) - Height(node.right);
    }

    public static Node Right(Node x, StringBuilder trace) {
        Node y = x.left;
        x.left = y.right;
        y.right = x;
        Update(x);
        Update(y);
        trace.Append('R');
        return y;
    }

    public static Node Left(Node x, StringBuilder trace) {
        Node y = x.right;
        x.right = y.left;
        y.left = x;
        Update(x);
        Update(y);
        trace.Append('L');
        return y;
    }

    public static Node Insert(Node node, int key, StringBuilder trace) {
        if (node == null) return new Node(key);
        if (key < node.key) node.left = Insert(node.left, key, trace);
        else if (key > node.key) node.right = Insert(node.right, key, trace);
        else return node;

        Update(node);
        if (Balance(node) > 1) {
            if (Balance(node.left) < 0) node.left = Left(node.left, trace);
            return Right(node, trace);
        }
        if (Balance(node) < -1) {
            if (Balance(node.right) > 0) node.right = Right(node.right, trace);
            return Left(node, trace);
        }
        return node;
    }

    public static void Inorder(Node node, List<int> output) {
        if (node == null) return;
        Inorder(node.left, output);
        output.Add(node.key);
        Inorder(node.right, output);
    }

    public static void Main(string[] args) {
        int[][] orders = [[30, 20, 10], [30, 10, 20], [10, 20, 30], [10, 30, 20]];
        foreach (int[] keys in orders) {
            Node root = null;
            var trace = new StringBuilder();
            var output = new List<int>();
            foreach (int key in keys) root = Insert(root, key, trace);
            Inorder(root, output);
            Console.WriteLine(trace + " " + root.key + " " + Height(root)
                               + " " + Balance(root) + " " + "[" + string.Join(", ", output) + "]");
        }
    }
}
