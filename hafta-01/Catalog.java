public class Catalog {
    static int firstIndex(int[] catalog, int target) {
        for (int index = 0; index < catalog.length; index++) {
            if (catalog[index] == target) {
                return index;
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        System.out.println(firstIndex(new int[]{41, 12, 41, 73}, 41));
    }
}
