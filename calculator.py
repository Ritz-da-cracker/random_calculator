def add():
  num1 = int(input("Enter the first number to add!"))
  num2 = int(input("Enter the second number to add!"))
  return num1 + num2
def sub():
  num1 = int(input("Enter the first number to subtract!"))
  num2 = int(input("Enter the second number to subtract!"))
  return num1 - num2
def multiply():
  num1 = int(input("Enter the first number to multiply!"))
  num2 = int(input("Enter the second number to multiply!"))
  return num1 * num2
def div():
  num1 = int(input("Enter the first number to divide!"))
  num2 = int(input("Enter the second number to divide!"))
  return num1 / num2
running = True

print("Random Calculator!")

while running:
  operation = str(insert("Would you like to \n 1. Add \n 2. Subtract \n 3. Multiply \n 4. Divide \n Enter a, b, c, or d."))
  if operation == "1":
    add()
  elif operation == "2":
    sub()
  elif operation == "3" :
    multiply()
  elif operation == "4":
    divide()
  else:
    print("Hmm...I don't think that is an operation! Maybe your finger slipped?")
  again = input("Would you like to play again? y/n").lower()
  if again == "n":
    running = False
print("Ok! Bye!")
