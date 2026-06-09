public class Variables {
    public static void main(String[] args) {
        String name = "Ada";
        int visits = 5;
        String line = String.format("%s has %d visits", name, visits);
        System.out.println(line);

        String lastLogin = null;                 // the billion-dollar mistake
        System.out.println("lastLogin == null: " + (lastLogin == null));
    }
}
