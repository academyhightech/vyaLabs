import java.util.Arrays;
import java.util.Comparator;

public class LibrarySort {
    record Loan(String name, int day) {}

    public static void main(String[] args) {
        Entry[] a = Entry.sample();
        Arrays.sort(a, Comparator.comparingInt(Entry::key));
        StringBuilder row = new StringBuilder();
        for (Entry e : a) row.append(e.key()).append('@').append(e.pos()).append(' ');
        System.out.println(row.toString().trim());
        Loan[] loans = {new Loan("Kaya", 3), new Loan("Acar", 1), new Loan("Kaya", 1), new Loan("Acar", 3)};
        Arrays.sort(loans, Comparator.comparing(Loan::name).thenComparingInt(Loan::day));
        row = new StringBuilder();
        for (Loan loan : loans) row.append(loan.name()).append(':').append(loan.day()).append(' ');
        System.out.println(row.toString().trim());
    }
}
