def div():

    try:
        n1 = int(input("Enter a number:"))
        n2 = int(input("Enter another number:"))
        n3 = n1/n2
        print(n3)

    except ZeroDivisionError:
        print("Can't divide by Zero")
    except (SyntaxError,IndentationError,ValueError):
        print("Please check your Program again..")
    else:
        print("No exception in the program")
    finally:
        print("End of the program...")
div()
