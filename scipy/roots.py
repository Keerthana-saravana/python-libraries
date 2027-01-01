from scipy.optimize import root
from numpy import cos
def eqn(x):
    return x+cos(x)
myroot=root(eqn,45)
print(myroot.x)

