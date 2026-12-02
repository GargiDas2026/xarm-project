import math
from calibration import ZERO, SIGN

D1, L2, L3, L4 = 89, 102, 97, 178   # mm
DEG_PER_STEP = 240 / 1000

def to_angle(sid, pos):
    return math.radians(SIGN[sid] * (pos - ZERO[sid]) * DEG_PER_STEP)

def forward(pos):
    """pos: dict {servo_id: position}. Returns gripper tip (x, y, z) in mm."""
    base = to_angle(6, pos[6])
    a5 = to_angle(5, pos[5])
    a4 = a5 + to_angle(4, pos[4])
    a3 = a4 + to_angle(3, pos[3])
    r = L2*math.sin(a5) + L3*math.sin(a4) + L4*math.sin(a3)
    z = D1 + L2*math.cos(a5) + L3*math.cos(a4) + L4*math.cos(a3)
    return r*math.cos(base), r*math.sin(base), z
