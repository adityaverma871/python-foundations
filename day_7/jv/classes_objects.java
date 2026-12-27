
public class classes_objects {

    // Class is a blueprint for creating Student objects
    static class Student {

        // Instance variables (properties of each Student object)
        String name;
        int age;
    }

    public static void main(String[] args) {

        // Creating the first object of Student class
        Student s1 = new Student();

        // Assigning values to the first object
        s1.name = "Aditya";
        s1.age = 21;

        // Printing the first object's data
        System.out.println("Student 1 Details:");
        System.out.println("Name: " + s1.name);
        System.out.println("Age: " + s1.age);


        // Creating the second object of Student class
        Student s2 = new Student();

        // Assigning different values to the second object
        s2.name = "Rahul";
        s2.age = 22;

        // Printing the second object's data
        System.out.println("\nStudent 2 Details:");
        System.out.println("Name: " + s2.name);
        System.out.println("Age: " + s2.age);
    }
}
