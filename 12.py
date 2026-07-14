#compute the angle of the triangle

import math
def calculate_angle_mbc(ab,bc):
    angle_mbc_rad=math.atan2(ab,bc)
    angle_mbc_deg=math.degrees(angle_mbc_rad)
    angle_mbc_round=round(angle_mbc_deg)
    return angle_mbc_round

ab=int(input())
bc=int(input())

if 0< ab<=100:
    angle_mbc=calculate_angle_mbc(ab,bc)
    print(angle_mbc)
else:
    print("invalid ip")