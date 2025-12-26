from pymodbus.client.sync import ModbusTcpClient

PLC_IP = "192.168.1.3"    # S7-1200 PLC IP address
PLC_PORT = 503
UNIT_ID = 2               # Modbus Unit ID (usually 1)

START_ADDR = 0            # 40001 = address 0
COUNT = 10                # Read 10 registers

def main():
    client = ModbusTcpClient(PLC_IP, port=PLC_PORT, timeout=3)
    try:
        if not client.connect():
            print("Unable to connect to PLC. Check IP address, LAN cable, and port 502.")
            return

        rr = client.read_holding_registers(START_ADDR, COUNT, unit=UNIT_ID)

        if rr.isError():
            print("Failed to read holding registers:", rr)
            return

        for i, v in enumerate(rr.registers):
            print(f"40001 + {i} = {int(v)}")

    except Exception as e:
        print("An error occurred:", e)
    finally:
        client.close()

if __name__ == "__main__":
    main()