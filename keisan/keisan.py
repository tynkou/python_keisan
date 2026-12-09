def  fullplus(a,b):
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
    if a==c:
        print("解なし")
    else:
        print((d-b)/(a-c))

def rectangle1_area(a,b):
    print(a*b)


def help_ja():
    print("使い方")
    print("fullplus(a,b) aからbまでの整数の和を計算します。")
    print("fulltimes(a,b) aからbまでの整数の積を計算します。")
    print("linear_equation(a,b,c,d) 連立方程式 ax+b=cx+d の解を求めます。")
    print("rectangle1_area(a,b) 長方形（正方形含む）の一辺の長さa,bを渡されたときに面積を計算します。")
    print("linear_equation(a,b,c,d) 連立方程式 ax+b=cx+d の解を求めます。")

def help_en():
    print("Usage")
    print("fullplus(a,b) calculates the sum of integers from a to b.")
    print("fulltimes(a,b) calculates the product of integers from a to b.")
    print("linear_equation(a,b,c,d) finds the solution of the linear equation ax+b=cx+d.")
    print("rectangle1_area(a,b) calculates the area of a rectangle (including squares) given side lengths a and b.")