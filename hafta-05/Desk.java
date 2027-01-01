public class Desk {
    static class Stack {
        final Integer[] data;
        int size;

        Stack(int capacity) {
            if (capacity < 1) throw new IllegalArgumentException("capacity");
            data = new Integer[capacity];
        }

        boolean push(int value) {
            if (size == data.length) return false;
            data[size] = value;
            size++;
            return true;
        }

        Integer pop() {
            if (size == 0) return null;
            size--;
            Integer value = data[size];
            data[size] = null;
            return value;
        }
    }

    static class RingQueue {
        final Integer[] data;
        int head, tail, size;

        RingQueue(int capacity) {
            if (capacity < 1) throw new IllegalArgumentException("capacity");
            data = new Integer[capacity];
        }

        boolean enqueue(int value) {
            if (size == data.length) return false;
            data[tail] = value;
            tail = (tail + 1) % data.length;
            size++;
            return true;
        }

        Integer dequeue() {
            if (size == 0) return null;
            Integer value = data[head];
            data[head] = null;
            head = (head + 1) % data.length;
            size--;
            return value;
        }
    }

    public static void main(String[] args) {
        Stack history = new Stack(3);
        RingQueue waiting = new RingQueue(3);
        for (int number : new int[]{12, 41, 73}) {
            history.push(number);
            waiting.enqueue(number);
        }
        System.out.println(history.pop() + " " + waiting.dequeue());
        waiting.enqueue(90);
        System.out.println(waiting.dequeue() + " " + waiting.dequeue()
                           + " " + waiting.dequeue());
    }
}
