using System;
using System.Text;

public readonly record struct Entry(int Key, int Pos) {
    public static Entry[] Sample() {
        int[] keys = {41, 12, 73, 30, 41, 18, 90, 5};
        var a = new Entry[keys.Length];
        for (int i = 0; i < keys.Length; i++) a[i] = new Entry(keys[i], i);
        return a;
    }

    public static void Show(long[] stats, Entry[] a) {
        var row = new StringBuilder($"{stats[0]} {stats[1]}");
        foreach (Entry e in a) row.Append(' ').Append(e.Key).Append('@').Append(e.Pos);
        Console.WriteLine(row);
    }
}
