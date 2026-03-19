class Calculator:
    def __init__(self):
        self.data = []
        try:
            with open("history.txt", "r") as f:
                self.data = f.read().splitlines()
        except FileNotFoundError:
            pass

    def add(self,a,b):
        res = a+b
        self.save("Addition", a, b, res)
        return res

    def sub(self,a,b):
        res = a-b
        self.save("Subtraction", a, b, res)
        return res

    def div(self,a,b):
        res = a/b
        self.save("Division", a, b, res)
        return res

    def mul(self,a,b):
        res = a*b
        self.save("Multiplication", a, b, res)
        return res

    def remainder(self,a,b):
        res = a%b
        self.save("Remainder", a, b, res)
        return res

    def power(self,a,b):
        res = a**b
        self.save("Power", a, b, res)
        return res

    def sq(self,a):
        res = a**0.5
        self.save("Square_Root", a, None, res)
        return res

    def save(self, operation, a, b, res):
        if b is not None:
            record = f"{operation}: {a}, {b} = {res:.2f}"
        else:
            record = f"{operation}: {a} = {res:.2f}"
        self.data.append(record)
        with open("history.txt", "a") as f:
            f.write(record + "\n")

    def show(self):
        if not self.data:
            print("No history yet.")
        else:
            print("\n--- Calculation History ---")
            for item in self.data:
                print(item)

cal = Calculator()
operations = {
    1: ("Addition", cal.add),
    2: ("Subtraction", cal.sub),
    3: ("Division", cal.div),
    4: ("Multiplication", cal.mul),
    5: ("Remainder", cal.remainder),
    6: ("Power", cal.power),
}
while True:
    try:
        print("\n*****\n1.Addition\n2.Subtraction\n3.Division\n4.Multiplication\n5.Remainder\n6.Power\n7.Square Root\n8.History\n9.Exit\n*****")
        ch = int(input("Enter Your Choice : "))
        if ch not in range(1,10):
            print("!!!!Invalid input try again!!!!")
        elif ch == 9:
            print("Bye!!!")
            break
        elif ch == 8:
            cal.show()
        elif ch == 7:
            a = float(input("Enter the Value:"))
            if a < 0:
                print("Cannot find square root of negative number")
            else:
                print("Square Root of",a,"is:",round(cal.sq(a),2))
        else:
            a=float(input("Enter a value : "))
            b=float(input("Enter b value : "))
            name, func = operations[ch]
            if b == 0 and func in [cal.div, cal.remainder]:
                if func == cal.div:
                    print("Cannot divide by zero")
                else:
                    print("Cannot find remainder when divisor is zero")
            else:
                print(name, "is:", round(func(a,b), 2)) 
    except Exception as e:
        print("!!!!Exception Found!!!!",e,sep="\n")
