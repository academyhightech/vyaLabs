using System;
using System.Collections.Generic;

public class Fastest
{
    public record struct Edge(int To, int Weight);

    public static string Find(Edge[][] graph, int start, int goal)
    {
        foreach (Edge[] row in graph)
            foreach (Edge e in row)
                if (e.Weight < 0) return "invalid";

        long[] dist = new long[graph.Length];
        Array.Fill(dist, long.MaxValue);
        int[] parent = new int[graph.Length];
        Array.Fill(parent, -1);
        dist[start] = 0;
        var queue = new PriorityQueue<int, (long, int)>();
        queue.Enqueue(start, (0, start));
        while (queue.TryDequeue(out int u, out var priority))
        {
            long cost = priority.Item1;
            if (cost != dist[u]) continue;
            if (u == goal)
            {
                var path = new List<int>();
                for (int v = u; v != -1; v = parent[v])
                    path.Add(v);
                path.Reverse();
                return cost + " " + string.Join(" ", path);
            }
            foreach (Edge e in graph[u])
            {
                int v = e.To;
                long candidate = cost + e.Weight;
                if (candidate < dist[v])
                {
                    dist[v] = candidate;
                    parent[v] = u;
                    queue.Enqueue(v, (candidate, v));
                }
            }
        }
        return "none";
    }

    public static Edge[][] Network(int wait) =>
        [[new(1, 5), new(2, 18)], [new(2, 6 + wait)], []];

    public static void Main()
    {
        foreach (int wait in new[] { 0, 6, 7, 8 })
            Console.WriteLine(Find(Network(wait), 0, 2));
    }
}
