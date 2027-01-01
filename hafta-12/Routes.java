import java.util.ArrayDeque;
import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;

public class Routes {
    static void dfs(int[][] graph, int u, boolean[] seen) {
        seen[u] = true;
        for (int v : graph[u]) {
            if (!seen[v]) dfs(graph, v, seen);
        }
    }

    static String routes(int[][] graph, int start, int goal) {
        int[] parent = new int[graph.length];
        Arrays.fill(parent, -1);
        parent[start] = start;
        var queue = new ArrayDeque<Integer>();
        queue.addLast(start);
        while (!queue.isEmpty()) {
            int u = queue.removeFirst();
            for (int v : graph[u]) {
                if (parent[v] == -1) {
                    parent[v] = u;
                    queue.addLast(v);
                }
            }
        }

        boolean[] seen = new boolean[graph.length];
        dfs(graph, start, seen);
        var missingBfs = new ArrayList<Integer>();
        var missingDfs = new ArrayList<Integer>();
        for (int i = 0; i < graph.length; i++) {
            if (parent[i] == -1) missingBfs.add(i);
            if (!seen[i]) missingDfs.add(i);
        }
        var path = new ArrayList<Integer>();
        if (parent[goal] != -1) {
            for (int v = goal; v != start; v = parent[v]) {
                path.add(v);
            }
            path.add(start);
            Collections.reverse(path);
        }
        return missingBfs + " | " + missingDfs + " | " + path;
    }

    public static void main(String[] args) {
        int[][] network = {{1, 2}, {3}, {4}, {0, 4}, {}, {2}};
        System.out.println(routes(network, 0, 4));
    }
}
