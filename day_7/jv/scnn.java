import java.util.Scanner;

public class scnn {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter your number:");
        
        String name = sc.nextLine();
        System.out.println("Hello "+ name);
        sc.close();
    } 
}
