import xarm
arm = xarm.Controller('USB')
arm.setPosition([[i, 500] for i in range(1, 7)], duration=2000, wait=True)
print("Home")
