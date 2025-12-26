from pymodbus.client.sync import ModbusTcpClient
import threading
import time

PLC_IP = "192.168.1.3"
PLC_PORT = 502
UNIT_ID = 1

START_ADDR = 0
COUNT = 10

stop_flag = False

def read_loop():
    global stop_flag
    client = ModbusTcpClient(PLC_IP, port=PLC_PORT, timeout=3)

    if not client.connect():
        print("Unable to connect to PLC. Check IP address, LAN cable, and port 502.")
        return

    print("Connected to PLC. Reading data...")
    print("Press 'q' then Enter to stop.")

    try:
        while not stop_flag:
            rr = client.read_holding_registers(START_ADDR, COUNT, unit=UNIT_ID)

            if rr.isError():
                print("Failed to read holding registers:", rr)
            else:
                print("----- PLC Data -----")
                for i, v in enumerate(rr.registers):
                    print(f"40001 + {i} = {int(v)}")

            time.sleep(1)

    except Exception as e:
        print("An error occurred:", e)
    finally:
        client.close()
        print("Connection closed.")

def stop_listener():
    global stop_flag
    while True:
        cmd = input()
        if cmd.lower() == "q":
            stop_flag = True
            break

def main():
    t1 = threading.Thread(target=read_loop)
    t2 = threading.Thread(target=stop_listener)

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Program stopped.")

if __name__ == "__main__":
    main()
