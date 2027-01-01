public class DispatchHeap {
    record Item(int priority, long serial, String label) {}

    private final Item[] data;
    private int size;
    private long serial;

    public DispatchHeap(int capacity) {
        if (capacity < 1) throw new IllegalArgumentException("capacity");
        data = new Item[capacity];
    }

    private static boolean before(Item a, Item b) {
        return a.priority() < b.priority()
            || (a.priority() == b.priority() && a.serial() < b.serial());
    }

    public boolean offer(int priority, String label) {
        if (size == data.length) return false;
        Item item = new Item(priority, serial++, label);
        int i = size++;
        while (i > 0) {
            int parent = (i - 1) / 2;
            if (!before(item, data[parent])) break;
            data[i] = data[parent];
            i = parent;
        }
        data[i] = item;
        return true;
    }

    public String poll() {
        if (size == 0) return null;
        Item first = data[0];
        Item last = data[--size];
        data[size] = null;
        if (size > 0) {
            int i = 0;
            while (i < size / 2) {
                int child = 2 * i + 1;
                if (child + 1 < size && before(data[child + 1], data[child]))
                    child++;
                if (!before(data[child], last)) break;
                data[i] = data[child];
                i = child;
            }
            data[i] = last;
        }
        return first.label();
    }

    public static void main(String[] args) {
        var queue = new DispatchHeap(4);
        queue.offer(2, "Z");
        queue.offer(1, "B");
        queue.offer(2, "A");
        queue.offer(1, "D");
        System.out.println(queue.poll() + " " + queue.poll() + " "
                         + queue.poll() + " " + queue.poll());
    }
}
