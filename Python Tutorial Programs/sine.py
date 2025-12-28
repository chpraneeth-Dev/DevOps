def sine(x, n):

  sum = 0
  term = x
  
  for i in range(1,n+1):
    
       sum+=term
       term=term*(-x*x)/(float)((2*i)*(2*i+1))
     
  return sum

x1 = int(input("Enter the value in degrees for  sine:"))
n = int(input("Enter no.of terms to be added:"))
rx=(3.14159/180.0)*x1;
res = sine(rx,n);
print(res)
