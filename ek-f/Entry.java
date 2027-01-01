record Entry(int key, int pos) {
    static Entry[] sample() {
        int[] keys = {41, 12, 73, 30, 41, 18, 90, 5};
        Entry[] a = new Entry[keys.length];
        for (int i = 0; i < keys.length; i++) a[i] = new Entry(keys[i], i);
        return a;
    }

    static void show(long[] stats, Entry[] a) {
        StringBuilder row = new StringBuilder(stats[0] + " " + stats[1]);
        for (Entry e : a) row.append(' ').append(e.key()).append('@').append(e.pos());
        System.out.println(row);
    }
}
