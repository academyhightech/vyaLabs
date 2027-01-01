using System;

public class Desk {
    public class Stack {
        public readonly int?[] data;
        public int size;

        public Stack(int capacity) {
            if (capacity < 1) throw new ArgumentException("capacity");
            data = new int?[capacity];
        }

        public bool Push(int value) {
            if (size == data.Length) return false;
            data[size] = value;
            size++;
            return true;
        }

        public int? Pop() {
            if (size == 0) return null;
            size--;
            int? value = data[size];
            data[size] = null;
            return value;
        }
    }

    public class RingQueue {
        public readonly int?[] data;
        public int head, tail, size;

        public RingQueue(int capacity) {
            if (capacity < 1) throw new ArgumentException("capacity");
            data = new int?[capacity];
        }

        public bool Enqueue(int value) {
            if (size == data.Length) return false;
            data[tail] = value;
            tail = (tail + 1) % data.Length;
            size++;
            return true;
        }

        public int? Dequeue() {
            if (size == 0) return null;
            int? value = data[head];
            data[head] = null;
            head = (head + 1) % data.Length;
            size--;
            return value;
        }
    }

    public static void Main(string[] args) {
        Stack history = new Stack(3);
        RingQueue waiting = new RingQueue(3);
        foreach (int number in new int[]{12, 41, 73}) {
            history.Push(number);
            waiting.Enqueue(number);
        }
        Console.WriteLine(history.Pop() + " " + waiting.Dequeue());
        waiting.Enqueue(90);
        Console.WriteLine(waiting.Dequeue() + " " + waiting.Dequeue()
                           + " " + waiting.Dequeue());
    }
}
