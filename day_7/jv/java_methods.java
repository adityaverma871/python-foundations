
public class java_methods {

    // Method returning an integer value
    // returnType = int, methodName = add, parameters = a and b
    static int add(int a, int b) {
        return a + b;
    }

    // Method without a return value
    // void means this method does not return any value
    static void greet() {
        System.out.println("Hello Aditya!");
    }

    // Method with multiple parameters
    // Calculates the area of a rectangle
    static double calculateArea(double length, double width) {
        return length * width;
    }

    // Method overloading: same method name, different parameter types
    static double add(double a, double b) {
        return a + b;
    }

    // Method overloading: same name, different number of parameters
    static int add(int a, int b, int c) {
        return a + b + c;
    }

    public static void main(String[] args) {

        // Calling a method without a return value
        greet();

        // Calling a method that returns an integer
        int result1 = add(10, 20);
        System.out.println("Integer addition: " + result1);

        // Calling overloaded method with double arguments
        double result2 = add(10.5, 20.5);
        System.out.println("Decimal addition: " + result2);

        // Calling overloaded method with three arguments
        int result3 = add(10, 20, 30);
        System.out.println("Addition of three numbers: " + result3);

        // Calling method with multiple parameters
        double area = calculateArea(5.5, 4.0);
        System.out.println("Rectangle area: " + area);
    }
}
