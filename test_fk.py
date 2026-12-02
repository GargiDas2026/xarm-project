import xarm
from kinematics import forward
arm = xarm.Controller('USB')
pos = {i: arm.getPosition(i) for i in range(1, 7)}
x, y, z = forward(pos)
print(f"x={x:.0f}  y={y:.0f}  z={z:.0f} mm")
