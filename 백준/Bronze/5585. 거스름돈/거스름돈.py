a= int(input())
b= 1000-a
result = 0
while (b!=0):
    while b>=500:
        
        result = result + b//500
        b=b%500
    while b>=100:
        
        result = result + b//100
        b=b%100
    while b>=50:
        
        result = result +b//50
        b=b%50
    while b>=10:
        
        result = result +b//10
        b=b%10
    while b>=5:
        
        result = result +b//5
        b=b%5 
    while b>=1:
        
        result= result +b//1 
        b=0
print(result)
    