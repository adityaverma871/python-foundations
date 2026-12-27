package projects;

import java.util.Scanner;

public class calculator {

    static double add(double a, double b) {
        return a + b;
    }

    static double subtract(double a, double b) {
        return a - b;
    }

    static double multiply(double a, double b) {
        return a * b;
    }

    static double divide(double a, double b) {

        if (b == 0) {
            throw new ArithmeticException("Cannot divide by zero.");
        }

        return a / b;
    }

    static double modulus(double a, double b) {

        if (b == 0) {
            throw new ArithmeticException("Cannot calculate modulus with zero.");
        }

        return a % b;
    }

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        while (true) {

            System.out.println("\n------ CALCULATOR ------");
            System.out.println("1. Addition");
            System.out.println("2. Subtraction");
            System.out.println("3. Multiplication");
            System.out.println("4. Division");
            System.out.println("5. Modulus");
            System.out.println("6. Exit");

            System.out.print("Enter choice: ");

            int choice = sc.nextInt();

            if (choice == 6) {
                break;
            }

            System.out.print("Enter first number: ");
            double a = sc.nextDouble();

            System.out.print("Enter second number: ");
            double b = sc.nextDouble();

            try {

                switch (choice) {

                    case 1:
                        System.out.println("Result: " + add(a, b));
                        break;

                    case 2:
                        System.out.println("Result: " + subtract(a, b));
                        break;

                    case 3:
                        System.out.println("Result: " + multiply(a, b));
                        break;

                    case 4:
                        System.out.println("Result: " + divide(a, b));
                        break;

                    case 5:
                        System.out.println("Result: " + modulus(a, b));
                        break;

                    default:
                        System.out.println("Invalid choice.");

                }

            } catch (ArithmeticException e) {

                System.out.println(e.getMessage());

            }

        }

        sc.close();
    }
}