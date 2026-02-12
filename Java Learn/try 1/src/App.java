import java.util.Scanner;

public class App 
{

        /*public static void main(String[] args) 
        {
          Scanner userinput = new Scanner(System.in);
          System.out.println("Enter the name: ");
          String name = userinput.nextLine();
          String[] username = name.split (",");
          System.out.print ("User name are: ");
          for(String x : username)
          {
            System.out.print (x+" ");
          }
        }*/
        public static void main(String[] args)
    {
        Scanner userinput = new Scanner(System.in);
        System.out.println("Input the word: ");
        String userput = userinput.nextLine();
        String[] word = userput.split("");
        System.out.print ("The Word are: ");
        for(String y: word)
        {
            System.out.println(y);
        }


    }
}
