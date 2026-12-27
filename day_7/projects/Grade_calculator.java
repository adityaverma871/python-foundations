package projects;

import java.util.Scanner;

public class Grade_calculator {

    static double calculateAverage(double total, int subjects) {

        return total / subjects;

    }

    static String calculateGrade(double average) {

        if (average >= 90) {

            return "A";

        } else if (average >= 75) {

            return "B";

        } else if (average >= 60) {

            return "C";

        } else if (average >= 40) {

            return "D";

        } else {

            return "F";

        }
    }

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.print("Enter student name: ");

        String name = sc.nextLine();

        double total = 0;

        int subjects = 5;

        boolean failed = false;

        for (int i = 1; i <= subjects; i++) {

            System.out.print("Enter marks for subject " + i + ": ");

            double marks = sc.nextDouble();

            if (marks < 0 || marks > 100) {

                System.out.println("Invalid marks.");

                sc.close();

                return;

            }

            total += marks;

            if (marks < 40) {

                failed = true;

            }

        }

        double average = calculateAverage(total, subjects);

        String grade = calculateGrade(average);

        System.out.println("\n------ RESULT ------");

        System.out.println("Name: " + name);

        System.out.println("Total: " + total);

        System.out.println("Average: " + average);

        System.out.println("Grade: " + grade);

        if (failed) {

            System.out.println("Result: FAIL");

        } else {

            System.out.println("Result: PASS");

        }

        sc.close();
    }
}