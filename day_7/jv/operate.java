public class operate {
    public static void main(String[] args) {
        int a = 10;
        int b = 20;

        System.out.println(a+b);
        System.out.println(a-b);
        System.out.println(a*b);
        System.out.println(a / b);
        System.out.println(a % b);

        //comparison operators...
        System.out.println(10 > 5);
        System.out.println(10 == 10);
        System.out.println(10 != 5);

        //logical operators 
        int age = 21;
        System.out.println(age >= 18 && age <= 60);
        System.out.println(age < 18 || age > 60);
        System.out.println(!(age >= 18));
    }
    
}
