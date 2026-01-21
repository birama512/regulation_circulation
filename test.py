def estPair(n):
    for i in range(0, n+1, 2):  
        print(i)    

def Fruit():
    fruits = ["pomme", "banane", "orange"]
    for fruit in fruits:
         print(f"J'aime les {fruit}s")

def pair(n):
    pair =[x for x in range(n+1) if x%2==0]
    print(pair)

def diviser(a, b):
    return a // b, a % b


quotient, reste = diviser(10, 3)
print(f"Quotient: {quotient}, Reste: {reste}")

pair(10)
estPair(10)
Fruit()
