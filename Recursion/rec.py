def fibo(n):
    i =0;
    j = 1;
    for _ in range(n-1):
        fibo = i+j
        i = j
        j = fibo
    print(fibo)
    
def fiborec(n):
    if(n ==0 or n ==1):
        return n
    return fiborec(n-1)+fiborec(n-2)
print(fiborec(9))