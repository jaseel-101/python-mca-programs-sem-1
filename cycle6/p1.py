class bank:
	def __init__(self,name,accnumber,typeof,balance):
		self.name=name
		self.accnumber=accnumber
		self.typeof=typeof
		self.balance=balance
	def display(self):
		print("Name:",self.name)
		print("Acc No:",self.accnumber)
		print("Typeof:",self.typeof)
		print("Balance:",self.balance)
	def deposit(self,amount):
		self.balance=self.balance+amount
	def displaybal(self):
		print("Balance:",self.balance)
	def withdraw(self,amount):
		if(self.balance-amount >= 0):
			self.balance=self.balance-amount
			print("Balance:",self.balance)
		else:
			print("Insufficient balance, withdraw is unsuccesful")
			print("Balance:",self.balance)
b=bank("Jaseel","262681","Zero Balance",0)
b.display()
a=int(input("Enter the amount you want to deposit:"))
b.deposit(a)
b.displaybal()
c=int(input("Enter the amount you want to withdraw:"))
b.withdraw(c)

