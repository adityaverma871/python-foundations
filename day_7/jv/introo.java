
public class introo {
    public static void main(String[] args) {
        String name = "Aditya";
        int age = 21;
        double marks = 85.23;
        char grade = 'A';
        boolean passed = true;

        System.out.println(name);
        System.out.println(age);
        System.out.println(marks);
        System.out.println(grade);
        System.out.println(passed);

        /* String stores text and is a reference type, not a primitive data type. */
        int number = 10;
        double result = number;
        System.out.println(result);

        /*explicit narrowing  */
        double price = 99.99;
        int converted = (int)price;
        System.out.println(converted);
    }
}