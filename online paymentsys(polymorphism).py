#2)ONLINE PAYMENT SYSTEM(POLYMORPHISM)
class payment:
    def pay(self,amount):
        pass
class creditcardpayment(payment):
    def pay(self,amount):
        print(f"paid {amount} using Credit Card.")
class UPIpayment(payment):
    def pay (self,amount):
        print(f"paid {amount} using UPI.")
class walletpayment(payment):
    def pay (self,amount):
        print(f"paid {amount} using wallet") 
payments=[creditcardpayment(),UPIpayment(),walletpayment()]
for payment in payments:
    payment.pay(1000)
