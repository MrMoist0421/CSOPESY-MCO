import java.util.Scanner;

public class AC1
{

        public static void main(String[] args) 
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
        }
}
