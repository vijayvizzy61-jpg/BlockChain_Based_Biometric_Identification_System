import java.util.*;
class Test
{
    public void add(int x,int y)
    {
        int z=x*y;
        System.out.println("The answer is"+z);
    }
    public void add(float x, float y)
    {
        int m=x+y;
        System.out.println("The answeris"+m)
    }
    public static void main(String args[])
    {
        Scanner s=new Scanner(System.in);
        Test c=new Test();
        c.add(2,3);
        c.add(2.0,3.0)
    }
}