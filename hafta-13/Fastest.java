import java.util.ArrayDeque;
import java.util.Arrays;
import java.util.Comparator;
import java.util.PriorityQueue;

public class Fastest {
    record Edge(int to, int weight) {}
    record Entry(long cost, int node) {}

    static String fastest(Edge[][] graph, int start, int goal) {
        for (Edge[] row : graph)
            for (Edge e : row)
                if (e.weight() < 0) return "invalid";

        long[] dist = new long[graph.length];
        Arrays.fill(dist, Long.MAX_VALUE);
        int[] parent = new int[graph.length];
        Arrays.fill(parent, -1);
        dist[start] = 0;
        var queue = new PriorityQueue<>(Comparator.comparingLong(Entry::cost)
                                                  .thenComparingInt(Entry::node));
        queue.add(new Entry(0, start));
        while (!queue.isEmpty()) {
            Entry item = queue.remove();
            int u = item.node();
            if (item.cost() != dist[u]) continue;
            if (u == goal) {
                var path = new ArrayDeque<String>();
                for (int v = u; v != -1; v = parent[v])
                    path.addFirst(Integer.toString(v));
                return item.cost() + " " + String.join(" ", path);
            }
            for (Edge e : graph[u]) {
                int v = e.to();
                long candidate = item.cost() + e.weight();
                if (candidate < dist[v]) {
                    dist[v] = candidate;
                    parent[v] = u;
                    queue.add(new Entry(candidate, v));
                }
            }
        }
        return "none";
    }

    static Edge[][] network(int wait) {
        return new Edge[][] {
            {new Edge(1, 5), new Edge(2, 18)}, {new Edge(2, 6 + wait)}, {}
        };
    }

    public static void main(String[] args) {
        for (int wait : new int[]{0, 6, 7, 8})
            System.out.println(fastest(network(wait), 0, 2));
    }
}
