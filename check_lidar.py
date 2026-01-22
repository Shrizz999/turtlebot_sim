import serial
import time

def try_speed(port, baud):
    print(f"Testing {baud}...")
    try:
        ser = serial.Serial(port, baud, timeout=1)
        ser.dtr = False
        time.sleep(0.1)
        
        # Reset Command (Works for most YDLidars)
        ser.write(b'\xA5\x40')
        time.sleep(1)
        
        if ser.in_waiting > 0:
            data = ser.read(7)
            # If we get data starting with 0xA5 0x5A, it's a match
            if len(data) >= 2 and data[0] == 0xA5 and data[1] == 0x5A:
                print(f"SUCCESS! Lidar found at baudrate: {baud}")
                print(f"Response: {data.hex()}")
                return True
            else:
                print(f"Received data but header mismatch: {data.hex()}")
        else:
            print("No response.")
        ser.close()
    except Exception as e:
        print(f"Error: {e}")
    return False

port = '/dev/ttyUSB0' # Ensure this matches your ls /dev/ttyUSB*
speeds = [115200, 128000, 153600, 230400, 512000]

print(f"Scanning port {port}...")
found = False
for b in speeds:
    if try_speed(port, b):
        found = True
        break

if not found:
    print("Failed to detect Lidar. Try unplugging/replugging.")
