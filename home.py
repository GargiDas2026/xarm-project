import xarm
from calibration import ZERO
arm = xarm.Controller('USB')
arm.setPosition([[i, ZERO[i]] for i in range(1, 7)], duration=2000, wait=True)
print("Home")
