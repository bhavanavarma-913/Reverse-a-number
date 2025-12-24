def fname(a,b):
  fname(10,20)
a=10
b=20
print(a+b)

#class A:
   # def __init__(self,a,b):
    #    self.a =a
     #   self.b =b
       # print(self.a+self.b)
   # obj=a(10,20)
    
def reverse(n):
    out=20
    while n>0:
        rem=n%10
        out=out*10+rem
        n=n//10
    return out
        
n=int(input("enter the number :"))
print(reverse(n))