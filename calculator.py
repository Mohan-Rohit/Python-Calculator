#Basic Calculator
import json

class Calculator:
    def __init__(self):
        self.data = []
        self.load()

    def load(self):
        try:
            with open("history.json", "r") as f:
                self.data = json.load(f)
        except FileNotFoundError:
            self.data = []
        except json.JSONDecodeError:
            self.data = []

    def save(self):
        try:
            with open("history.json", "w") as f:
                json.dump(self.data, f, indent=4)
        except Exception as e:
            print("Data is not saved !!!")

    def record(self, operation, a, b, result):
        entry = {
            "operation": operation,
            "a": a,
            "b": b,
            "result": round(result, 2)
        }
        self.data.append(entry)
        self.save()

    def add(self,a,b):
        res = a+b
        self.record("Addition", a, b, res)
        return res

    def sub(self,a,b):
        res = a-b
        self.record("Subtraction", a, b, res)
        return res

    def div(self,a,b):
        if b == 0:
            raise ValueError("b cannot be zero")
        res = a/b
        self.record("Division", a, b, res)
        return res

    def mul(self,a,b):
        res = a*b
        self.record("Multiplication", a, b, res)
        return res

    def remainder(self,a,b):
        if b == 0:
            raise ValueError("b cannot be zero")
        res = a%b
        self.record("Remainder", a, b, res)
        return res

    def power(self,a,b):
        res = a**b
        self.record("Power", a, b, res)
        return res

    def sq(self,a):
        res = a**0.5
        self.record("Square_Root", a, None, res)
        return res
    
    def show(self):
        if not self.data:
            print("No history yet.")
        else:
            print("\n--- Calculation History ---")
            for i,item in enumerate(self.data,1):
                if item["b"] is None:
                    print(f"{i} : {item['operation']} {item['a']} result = {item['result']}")
                else:
                    print(f"{i} : {item['operation']} {item['a']} {item['b']} result = {item['result']}")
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
                res = cal.sq(a)
                print(f"Square root of {a} is {res:.2f}")
        else:
            a=float(input("Enter a value : "))
            b=float(input("Enter b value : "))
            name, func = operations[ch]
            res = func(a,b)
            print(f"{a} {name} {b} is {res:.2f}")
    except ValueError:
        print("Invalid input! Please enter a number.")
    except Exception as e:
        print("!!!!Exception Found!!!!",e,sep="\n")
