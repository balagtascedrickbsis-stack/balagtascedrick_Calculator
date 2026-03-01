def BalagtasCalculator():
    print("======SIMPLE CALCULATOR======")
    print("        Enter Numbers")
    print("")
    try:
        BalagtasNum1 = float(input(" Enter first number  : "))
        BalagtasNum2 = float(input(" Enter second number : "))
    except ValueError:
        print("-*-*-*-*-*-*-*-*-*-*-*-*-*-*-")
        print("  You're using it wrong >:(")
        print("-*-*-*-*-*-*-*-*-*-*-*-*-*-*-")

        return

    BalagtasError = False

    while BalagtasError == False:
        print("-----------------------------")
        print("\n      Select Operation: ")
        print("")
        print("    1. Addition       (+)")
        print("    2. Subtraction    (-)")
        print("    3. Multiplication (*)")
        print("    4. Division       (/)")
        BalagtasChoice = input("\nEnter Choice : ")
        print("=============================")

        if BalagtasChoice == "1":
            BalagtasResult = BalagtasNum1 + BalagtasNum2
            print("-+-+-+-+-+-+-+-+-+-+-+-+-+-+-")
            print(f" Result: {BalagtasNum1} + {BalagtasNum2} = {BalagtasResult}")
            print("-+-+-+-+-+-+-+-+-+-+-+-+-+-+-")
            break

        elif BalagtasChoice == "2":
            BalagtasResult = BalagtasNum1 - BalagtasNum2
            print("-+-+-+-+-+-+-+-+-+-+-+-+-+-+-")
            print(f" Result: {BalagtasNum1} - {BalagtasNum2} = {BalagtasResult}")
            print("-+-+-+-+-+-+-+-+-+-+-+-+-+-+-")
            break

        elif BalagtasChoice == "3":
            BalagtasResult = BalagtasNum1 * BalagtasNum2
            print("-+-+-+-+-+-+-+-+-+-+-+-+-+-+-")
            print(f" Result: {BalagtasNum1} * {BalagtasNum2} = {BalagtasResult}")
            print("-+-+-+-+-+-+-+-+-+-+-+-+-+-+-")
            break

        elif BalagtasChoice == "4":
            if BalagtasNum2 == 0:
                print("-*-*-*-*-*-*-*-*-*-*-*-*-*-*-")
                print(" You can't Divide by Zero :P ")
                print("-*-*-*-*-*-*-*-*-*-*-*-*-*-*-")
                return
            BalagtasResult = BalagtasNum1 / BalagtasNum2
            print("-+-+-+-+-+-+-+-+-+-+-+-+-+-+-")
            print(f" Result: {BalagtasNum1} / {BalagtasNum2} = {BalagtasResult}")
            print("-+-+-+-+-+-+-+-+-+-+-+-+-+-+-")
            break

        else:
            print("-*-*-*-*-*-*-*-*-*-*-*-*-*-*-")
            print("  You can only type (1-4)  :D")
            print("-*-*-*-*-*-*-*-*-*-*-*-*-*-*-")


BalagtasLoop = True

while BalagtasLoop:
    BalagtasCalculator()
    while True:
        print("=============================")
        BalagtasInput = input("CONTINUE? [y/n] : ")
        print("=============================")

        if BalagtasInput == "y" or BalagtasInput == "Y":
            break
        elif BalagtasInput == "n" or BalagtasInput == "N":
            print("-*-*-*-*-*-*-*-*-*-*-*-*-*-*-")
            print(" Thanks for trying me out <3")
            print("-*-*-*-*-*-*-*-*-*-*-*-*-*-*-")
            BalagtasLoop = False
            break
        else:
            print("-----------------------------")
            print("Type Y for Yes or N for No :P")
            print("-----------------------------")


