import matplotlib.pyplot as plt
import sympy as sym
from sympy.plotting import plot
import numpy as np

#記号の定義
t=sym.symbols('t')
x=sym.Function('x')

#パラメータ
m=1
c=0.4
k=4
A=1
w=1.8

#微分方程式
f=sym.Eq(m*x(t).diff(t,2)+c*x(t).diff(t)+k*x(t),A*sym.sin(w*t))

#初期条件
ics={
    x(t).subs(t,0):1,#x(0)=0
    x(t).diff(t).subs(t,0):0#v(0)=0
}

#解
sol=sym.dsolve(f,ics=ics)

#右辺だけ
x_sol=sol.rhs

#numpyへ変換
x_func=sym.lambdify(t,x_sol,'numpy')

# 時間データ
t_vals = np.linspace(0, 20, 2000)

# xデータ
x_vals = x_func(t_vals)

# グラフ
plt.plot(t_vals, x_vals)

plt.xlabel("t")
plt.ylabel("x(t)")
plt.title("Damped Oscillation")
plt.grid(True)

plt.show()