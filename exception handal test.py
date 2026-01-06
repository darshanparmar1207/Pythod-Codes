def printmarks(m1,m2):
    if(m1<0 or m2<0):
        raise Exception("marks can not be negitive")
    print("marks of hindi  :",m1,"marks of english  :",m2)
m1=int(input("enter marks of hindi  :"))
m2=int(input("neter marks of english  :"))
try:
    printmarks(m1,m2)
except Exception as ex:
    print("negetivbe marks probleam",ex)
print("other statements ")