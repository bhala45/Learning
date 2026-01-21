a = 10;
b = 20;
c = a + b;
r1 = -b + (b**2 - 4*a*c)**0.5 / (2*a);
r2 = -b - (pow((b**2 - 4*a*c),0.5)) / (2*a);

print("Roots of the equation are:", r1, r2);