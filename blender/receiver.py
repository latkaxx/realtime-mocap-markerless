import bpy
import socket
import json
import math

UDP_IP = "127.0.0.1"
UDP_PORT = 7000

if "sock" in globals() and sock:
    try:
        sock.close()
    except Exception:
        pass

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind((UDP_IP, UDP_PORT))
sock.setblocking(False)

ARMATURE_NAME = "Armature" 
BONE_NAME = "lowerarm.R" 

def update_mocap():
    try:
        latest_data = None
        while True:
            try:
                latest_data, _ = sock.recvfrom(1024)
            except (BlockingIOError, OSError):
                break

        if latest_data:
            payload = json.loads(latest_data.decode("utf-8"))
            angle = payload.get("right_elbow_angle")

            if angle is not None:
                armature = bpy.data.objects.get(ARMATURE_NAME)
                if armature and armature.pose:
                    bone = armature.pose.bones.get(BONE_NAME)
                    if bone:
                        bone.rotation_mode = "XYZ"
                        bend_deg = 180.0 - float(angle)
                        bone.rotation_euler.x = math.radians(bend_deg)
                        armature.update_tag()
                        
    except Exception as e:
        print("Mocap error:", e)

    return 0.02

if bpy.app.timers.is_registered(update_mocap):
    bpy.app.timers.unregister(update_mocap)

bpy.app.timers.register(update_mocap)

