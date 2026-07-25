import serial
import serial.tools.list_ports
import time
import sys

def scan_instruments(baudrates=[9600, 115200], timeout=1.0):
    ports = list(serial.tools.list_ports.comports())
    if not ports:
        print("No COM ports found.")
        return {}
        
    instruments_found = {}
    for port_info in ports:
        port = port_info.device
        description = port_info.description
        
        for baud in baudrates:
            try:
                with serial.Serial(
                    port=port,
                    baudrate=baud,
                    bytesize=serial.EIGHTBITS,
                    parity=serial.PARITY_NONE,
                    stopbits=serial.STOPBITS_ONE,
                    timeout=timeout,
                    write_timeout=timeout
                ) as ser:
                    ser.reset_input_buffer()
                    ser.reset_output_buffer()
                    ser.write(b"*IDN?\n")
                    ser.flush()
                    time.sleep(0.2)
                    response = ser.readline()
                    if response:
                        try:
                            decoded = response.decode("ascii").strip()
                            if decoded:
                                instruments_found[port] = {
                                    "idn": decoded,
                                    "baudrate": baud,
                                    "description": description
                                }
                                break
                        except UnicodeDecodeError:
                            pass
            except serial.SerialException:
                break
    return instruments_found

if __name__ == "__main__":
    found = scan_instruments()
    for port, info in found.items():
        print(f"FOUND:{port}:{info['baudrate']}:{info['idn']}")
