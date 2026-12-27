
import java.util.Scanner;

public class scnn {
    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        // Reading integers
        System.out.print("Enter your age: ");
        int age = sc.nextInt();

        // Reading decimal numbers
        System.out.print("Enter your marks: ");
        double marks = sc.nextDouble();

        sc.nextLine(); // Consume leftover newline

        // Reading a full line
        System.out.print("Enter your full name: ");
        String name = sc.nextLine();

        System.out.println("\n--- Student Details ---");
        System.out.println("Name: " + name);
        System.out.println("Age: " + age);
        System.out.println("Marks: " + marks);

        sc.close();

    }
}
