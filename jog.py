import xarm
arm = xarm.Controller('USB')
while True:
    cmd = input("servo change (e.g. 5 10), or q: ")
    if cmd == "q": break
    sid, step = map(int, cmd.split())
    pos = arm.getPosition(sid) + step
    arm.setPosition(sid, pos, duration=300, wait=True)
    print(f"servo {sid} -> {pos}")
