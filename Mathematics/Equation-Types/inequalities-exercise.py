# inequalities_exercises.py

""" Inequality Exercises """
import numpy as np
from matplotlib.lines import lineStyles
from torch.distributed.tensor import linspace

"""
    1. Simple Inequality with a Loop
       Find all integer x in [a, b] such that 2x – 5 > 3.

    Exercise:
    Write a function `filter_simple(a, b)` that returns a list of all x in the inclusive range [a, b]
    satisfying 2*x - 5 > 3, then print the result for a = -5, b = 10.
"""
# Your Solution...
def filter_simple(a,b):
    siyahi = []
    for x in range (a,b+1):
        if(2*x - 5 > 3):
            siyahi.append(x)

    return siyahi


print("the result for filter_sample[a,b]: ",filter_simple(-5,10))
"""
    2. Symbolic Solution with Sympy
       Solve the quadratic inequality x² – 4x + 3 ≤ 0 symbolically.

    Exercise:
    Use sympy’s `solve_univariate_inequality` to find the solution set of
        x**2 - 4*x + 3 <= 0
    and print it.
"""
# Your Solution...
import sympy as sp
x=sp.symbols('x',real=True)
hell = sp.solve_univariate_inequality(x**2 - 4*x + 3 <= 0, x)
print ("salution for x^2 - 4*x +3 <= 0: ",hell)

"""
    3. System of Linear Inequalities with Sympy
       Find the overlap region for:
           x + 2y ≤ 6
           2x -  y ≥ 1

    Exercise:
    Use sympy’s `reduce_inequalities` (or equivalent) to solve the system
        [x + 2*y <= 6,  2*x - y >= 1]
    and display the solution conditions.
"""
# Your Solution...
import sympy as sp
x,y=sp.symbols('x y',real=True)
hell_x=sp.reduce_inequalities([x + 2*y <= 6 , 2*x - y >= 1], x )
hell_y=sp.reduce_inequalities([x + 2*y <= 6 , 2*x - y >= 1], y )

print(hell_x,hell_y)
"""
    4. Graphing a Feasible Region with Matplotlib
       Plot the region defined by:
           y ≥ x - 1
           y ≤ -2*x + 4

    Exercise:
    Create a grid over x,y in [-1, 5] and use numpy + matplotlib to shade the intersection
    of the two half-planes. Draw the boundary lines and show the feasible region.
"""
# Your Solution...
import numpy as np
import matplotlib.pyplot as plt
x_value=np.linspace(-1,5,400)
y_value=np.linspace(-1,5,400)
X ,Y=np.meshgrid(x_value,y_value)
sahe_1=(Y >= X -1)
sahe_2=(Y <= -2*X + 4)
feasible= sahe_1 & sahe_2

plt.figure(figsize=(6,6))
plt.contourf(X,Y,feasible ,levels=[-0.5,0.2,1],alpha=1)


plt.plot(x_value,x_value-1,'b-',label="y ≥ x - 1")
plt.plot(x_value,-2*x_value+4,'g-',label="y ≤ -2*x + 4")

plt.title("Feasible region {y ≥ x - 1 & y ≤ -2*x + 4}")
plt.xlabel('x')
plt.ylabel('y')
plt.legend(loc='best')
plt.grid(True,linestyle="--",linewidth=0.5,alpha=0.5)
plt.xlim(-1,5)
plt.ylim(-1,5)
plt.show()

"""
    5. Using a List Comprehension
       Filter values in [-5,5] satisfying |x| < 3

    Exercise:
    Write a single list comprehension that produces all integers x between -5 and 5
    for which abs(x) < 3, then print the resulting list.
"""
# Your Solution...
a=5
b=-5
list=[x for x in range(b,a+1) if abs(x) < 3]
print (list)