
import java.util.Scanner;
public class ATM {
    public static void main(String[] args){
        double balance = 1000.0;
        Scanner sc = new Scanner(System.in);
        while(true){
            System.out.println("\n1.Check Balance 2.Deposit 3.Withdraw 4.Exit");
            int c = sc.nextInt();
            if(c==1) System.out.println("Balance: "+balance);
            else if(c==2){ System.out.print("Deposit: "); double d=sc.nextDouble(); balance+=d; }
            else if(c==3){ System.out.print("Withdraw: "); double w=sc.nextDouble(); if(w>balance) System.out.println("Insufficient"); else balance-=w; }
            else break;
        }
        sc.close();
    }
}
