import xarm
arm = xarm.Controller('USB')
for i in range(1, 7):
    print(i, arm.getPosition(i))
