package courses.faisalmenon.oops.abstraction;

public class SavingsAccount extends BankAccount{
    @Override
    public void deposit(double amount){
        System.out.println("Deposited");
    }
    @Override
    public void withdraw(double amount){
        System.out.println("Withdrawn");
    }
}
