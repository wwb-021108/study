# 做出一个钱包余额的程序
money = 5000
print("钱包余额：",money)

# 假设我买了一个冰淇淋花费8元
money = money - 8
# 假设买了可乐花费3元
money = money - 3
print("钱包余额：",money)

# type（）是用来查看数据类型的代码
# 使用方法如下：
# 1.直接用
print(type("查看数据类型"))
print(type(666))
print(type(3.1415926))

# 2.type（）是个返回值，因此可以赋值到变量
#   后续用type（）查看变量所存储的数据类型
str_type = type("查看数据类型")
int_type = type(666)
float_type = type(3.1415926)
print(str_type)
print(int_type)
print(float_type)

# 数据类型之间的转换，int(X),float(X),str(X)即可
# 1.万物皆可转为字符串
str_num = str(666)
str_num2 = str(3.1415926)
print(type(str_num))
print(type(str_num2))

# 2.字符串和int之间的转化必须要保证字符串全由数字构成
# 3.int和float之间也可以相互转化，int加.0 float去掉小数部分即可
int_num = int("666")
int_num2 = int(3.1415926)
print(type(int_num))
print(type(int_num2))
"""但是要注意,整和浮点之间的转化,可能会损失精度,这很好理解"""


# 第一天的任务如下
print("Hello Quant!")

P = 10000
R = 0.05
N = 3
F = P* (1+R)**N
print("复利终值为：",F , "元")

code = '000001.sz'
shares = 100
price = 12.5
value = shares * price
print("股票000001.sz的市值为:",value , "元")