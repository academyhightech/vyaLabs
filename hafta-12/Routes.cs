using System;
using System.Collections.Generic;

public class Routes
{
    static void Dfs(int[][] graph, int u, bool[] seen)
    {
        seen[u] = true;
        foreach (int v in graph[u])
            if (!seen[v]) Dfs(graph, v, seen);
    }

    static string Format(List<int> items) => "[" + string.Join(", ", items) + "]";

    public static string Find(int[][] graph, int start, int goal)
    {
        int[] parent = new int[graph.Length];
        Array.Fill(parent, -1);
        parent[start] = start;
        var queue = new Queue<int>();
        queue.Enqueue(start);
        while (queue.Count > 0)
        {
            int u = queue.Dequeue();
            foreach (int v in graph[u])
            {
                if (parent[v] == -1)
                {
                    parent[v] = u;
                    queue.Enqueue(v);
                }
            }
        }

        bool[] seen = new bool[graph.Length];
        Dfs(graph, start, seen);
        List<int> missingBfs = [], missingDfs = [], path = [];
        for (int i = 0; i < graph.Length; i++)
        {
            if (parent[i] == -1) missingBfs.Add(i);
            if (!seen[i]) missingDfs.Add(i);
        }
        if (parent[goal] != -1)
        {
            for (int v = goal; v != start; v = parent[v])
                path.Add(v);
            path.Add(start);
            path.Reverse();
        }
        return $"{Format(missingBfs)} | {Format(missingDfs)} | {Format(path)}";
    }

    public static void Main()
    {
        int[][] network = [[1, 2], [3], [4], [0, 4], [], [2]];
        Console.WriteLine(Find(network, 0, 4));
    }
}
