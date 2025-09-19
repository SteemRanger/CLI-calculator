#
def Operation(n1, ac , n2):
    if ((n1.strip()+n2.strip()).replace(".","")).isnumeric() == True:
        if ac == "+":
            return float(n1) + float(n2)
        
        elif ac == "-":
            return float(n1) - float(n2)
        
        elif ac == "*":
            return float(n1) * float(n2)
        
        elif ac == "/":
            if n2 != 0:
                return float(n1) / float(n2)
            else:
                return "error division by 0"
        
        elif ac == "^":
            return float(n1).__pow__(float(n2))
        
        elif ac == "%":
            return float(n1) % float(n2)
        
        else:
            return "error invalid syntax"
    else:
        return "error number/s aren't numeric"


lst = []
boot = True
cnt = 1
print("WELCOME TO ONIX 0.1--------------------")
while boot == True:
    print("Operation", cnt)
    n1 = input("number 1: ")

    if n1 == "/history":
        print("---------------------------------------")
        print("History:")
        f = open("Onix_history.txt","r")
        lst = f.readlines()
        for n in lst:
            print(n.strip("\n"))
        f.close()
        print("---------------------------------------")

    elif n1 == "/hclear":
        print("---------------------------------------")
        f = open("Onix_history.txt","w")
        f.close()
        cnt = 1
        print("-history has been cleared-")
        print("---------------------------------------")

    elif n1 == "/shutdown":
        boot = False
        print("-shuting down...-")
    
    elif n1 == "/help":
        print("---------------------------------------")
        print("Commands:")
        print("/history")
        print("/hclear")
        print("/shutdown")
        print("/result")
        print("---------------------------------------")

    elif n1 == "/result":
        f = open("Onix_history.txt","r")
        n1 = f.read().splitlines()[-1][13:]
        print("number 1:", n1)
        f.close()

        ac = input("action syntax(+,-,/,*,^,%) [c to cancel]: ")
        if ac == "c":
            pass
        else:
            n2 = input("number 2: ")
            f = open("Onix_history.txt","a")
            f.write("Operation " + str(cnt) + ": " + str(Operation(n1,ac,n2)) + " \n")
            f.close()
            print("Result:",Operation(n1,ac,n2))
            cnt+=1
            print("---------------------------------------")

    else:
       ac = input("action syntax(+,-,/,*,^,%) [c to cancel]: ")
       if ac == "c":
            pass
       else:
            n2 = input("number 2: ")
            f = open("Onix_history.txt","a")
            f.write("Operation " + str(cnt) + ": " + str(Operation(n1,ac,n2)) + " \n")
            f.close()
            print("Result:",Operation(n1,ac,n2))
            cnt+=1
            print("---------------------------------------")
        