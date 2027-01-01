using System;
using System.Linq;

public static class LibrarySort {
    record Loan(string Name, int Day);

    public static void Main() {
        Entry[] a = Entry.Sample();
        Entry[] byKey = a.OrderBy(e => e.Key).ToArray();
        Console.WriteLine(string.Join(" ", byKey.Select(e => $"{e.Key}@{e.Pos}")));
        Loan[] loans = {new("Kaya", 3), new("Acar", 1), new("Kaya", 1), new("Acar", 3)};
        var ordered = loans.OrderBy(loan => loan.Name, StringComparer.Ordinal).ThenBy(loan => loan.Day);
        Console.WriteLine(string.Join(" ", ordered.Select(loan => $"{loan.Name}:{loan.Day}")));
    }
}
