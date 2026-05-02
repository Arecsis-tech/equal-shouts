a,b=map(int,input().split())
x=0
y=0
for i in range(a):
    c,d=map(int,input().split())
    x=x+d
for i in range(b):
    e,f=map(int,input().split())
    y=y+f
if x/a==y/b:
    print("same")
else:
    print("different")
    
