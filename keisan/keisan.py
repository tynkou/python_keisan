def fullplus(a,b):
    print((a+b)*(b-a+1)//2)

def fulltimes(a,b):
    ans=1
    for i in range(a,b+1):
        ans*=i
    print(ans)

def linear_equation(a,b,c,d):
    #ax+b=cx+d
    #ax-cx=d-b
    #x(a-c)=d-b
    print((d-b)/(a-c))

