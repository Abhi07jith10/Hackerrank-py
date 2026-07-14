#convert the given str to polar co ordinates
import cmath
z=(input("enter the complex no:"))
z=complex(z)

r,theta=cmath.polar(z)
print(r)
print(theta)