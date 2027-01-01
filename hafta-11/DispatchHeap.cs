#nullable enable
using System;

public class DispatchHeap {
    private record Item(int Priority, long Serial, string Label);

    private readonly Item?[] data;
    private int size;
    private long serial;

    public DispatchHeap(int capacity) {
        if (capacity < 1) throw new ArgumentException("capacity");
        data = new Item[capacity];
    }

    private static bool Before(Item a, Item b) {
        return a.Priority < b.Priority
            || (a.Priority == b.Priority && a.Serial < b.Serial);
    }

    public bool Offer(int priority, string label) {
        if (size == data.Length) return false;
        Item item = new Item(priority, serial++, label);
        int i = size++;
        while (i > 0) {
            int parent = (i - 1) / 2;
            if (!Before(item, data[parent]!)) break;
            data[i] = data[parent];
            i = parent;
        }
        data[i] = item;
        return true;
    }

    public string? Poll() {
        if (size == 0) return null;
        Item first = data[0]!;
        Item last = data[--size]!;
        data[size] = null;
        if (size > 0) {
            int i = 0;
            while (i < size / 2) {
                int child = 2 * i + 1;
                if (child + 1 < size && Before(data[child + 1]!, data[child]!))
                    child++;
                if (!Before(data[child]!, last)) break;
                data[i] = data[child];
                i = child;
            }
            data[i] = last;
        }
        return first.Label;
    }

    public static void Main(string[] args) {
        var queue = new DispatchHeap(4);
        queue.Offer(2, "Z");
        queue.Offer(1, "B");
        queue.Offer(2, "A");
        queue.Offer(1, "D");
        Console.WriteLine(queue.Poll() + " " + queue.Poll() + " "
                         + queue.Poll() + " " + queue.Poll());
    }
}
