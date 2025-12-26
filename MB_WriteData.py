from pymodbus.client.sync import ModbusTcpClient

# -------------------------
# CONFIGURATION
# -------------------------
PLC_IP = "192.168.1.3"    # S7-1200 PLC IP address
PLC_PORT = 502
UNIT_ID = 1               # Modbus Unit ID

START_ADDR = 0            # 40001 = address 0
WRITE_VALUE = 404         # Value to write (INT)
READ_COUNT = 6            # ARRAY[0..5] = 6 registers

TIMEOUT = 3


def main():
    client = ModbusTcpClient(PLC_IP, port=PLC_PORT, timeout=TIMEOUT)

    try:
        if not client.connect():
            print("Unable to connect to PLC")
            return

        print("PLC connection successful")

        # -------------------------
        # WRITE HOLDING REGISTER
        # -------------------------
        print(f"Writing value {WRITE_VALUE} to 40001")

        wr = client.write_register(
            address=START_ADDR,
            value=int(WRITE_VALUE),
            unit=UNIT_ID
        )

        if wr.isError():
            print("Failed to write value:", wr)
            return

        print("Write operation completed successfully")

        # -------------------------
        # READ BACK (VERIFY)
        # -------------------------
        rr = client.read_holding_registers(
            address=START_ADDR,
            count=READ_COUNT,
            unit=UNIT_ID
        )

        if rr.isError():
            print("Failed to read back values:", rr)
            return

        print("Holding Register values:")
        for i, v in enumerate(rr.registers):
            print(f"40001 + {i} = {int(v)}")

    except Exception as e:
        print("An error occurred:", e)

    finally:
        client.close()
        print("Connection closed")


if __name__ == "__main__":
    main()
