from lpy0 import LinePy

# ایجاد یک نمونه از کلاس LinePy
linepy = LinePy()

# دریافت معادله خط از کاربر
equation = input("Enter the equation of the line (e.g., 'y=2*x+5')  :   ")

# رسم خط بر اساس معادله واردشده
linepy.draw_line_equation(equation)