#PILLARS OF OOP :ABSTRACTION AND ENCAPSULATION
#FOUR PILLARS OF OOP:ABSTRACTION,ENCAPSULATION,INHERITANCE AND POLYMORPHISM
#ABSTRACTION:hiding implementation detail and showing user only useful things necessary
class Car:
    def __init__(self):
        self.accelerator=False
        self.brake=False
        self.clutch=False
    def start(self):
        self.clutch=True
        self.accelerator=True
        self.brake=True
        print("car started")
car1=Car()
car1.start() #we know car started but not what is in class true clutch etc its ABSTRACTION
#ENCAPSULATION :WE CREATE CAPSULE OF DATA ANF FUNCTION IN SINGLE UNIT , A CLASS HAS ATT AND METHOD SO ITS AN ENCAPSULATION
#DEFINITION OF BOTH IS IMP
#PRACTICE
class Account:
    def __init__(self,balance,acc_no):
        self.balance=balance
        self.acc_no=acc_no
    def debit(self):#def debit(self,ammount)
        amount=int(input("enter amount to deduct:"))
        self.balance=self.balance-amount
        print("Rs.",amount,"was debited")
        print("total balance:",self.get_Balance())
    def credit(self):
        cr_amount=int(input("enter amount to credit:"))
        self.balance=self.balance+cr_amount
        print("Rs.",cr_amount,"was credited")
        print("total balance:",self.get_Balance())
    def get_Balance(self):
        return self.balance
acc1=Account(25000,"1212Abc")
acc1.credit()






