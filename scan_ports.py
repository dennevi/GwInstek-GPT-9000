import serial
import serial.tools.list_ports
import time

def scan_instruments(baudrates=[9600, 115200], timeout=1.0):
    """
    Scans all available COM ports in the system.
    Iterates over each port, sends the SCPI identification query (*IDN?)
    and prints the connected instrument model.
    """
    print("==================================================")
    print("          Instrument Port Scanner (SCPI)")
    print("==================================================")
    
    # Retrieve list of all available hardware/virtual COM ports
    ports = list(serial.tools.list_ports.comports())
    if not ports:
        print("No COM ports found in the system.")
        return {}
        
    print(f"Found {len(ports)} serial port(s). Starting scan...\n")
    instruments_found = {}
    
    for port_info in ports:
        port = port_info.device
        description = port_info.description
        print(f"Scanning port {port} ({description})...")
        
        connected = False
        for baud in baudrates:
            try:
                # Open port with a short timeout to prevent blocking on empty ports
                with serial.Serial(
                    port=port,
                    baudrate=baud,
                    bytesize=serial.EIGHTBITS,
                    parity=serial.PARITY_NONE,
                    stopbits=serial.STOPBITS_ONE,
                    timeout=timeout,
                    write_timeout=timeout
                ) as ser:
                    
                    # Clear buffers
                    ser.reset_input_buffer()
                    ser.reset_output_buffer()
                    
                    # Send standard SCPI identification command with both common terminators
                    ser.write(b"*IDN?\n")
                    ser.flush()
                    
                    # Wait briefly for instrument to parse and respond
                    time.sleep(0.2)
                    
                    # Read response
                    response = ser.readline()
                    if response:
                        try:
                            decoded_response = response.decode("ascii").strip()
                            if decoded_response:
                                print(f"  [SUCCESS] Found device on {port} @ {baud} bps: {decoded_response}")
                                instruments_found[port] = {
                                    "idn": decoded_response,
                                    "baudrate": baud,
                                    "description": description
                                }
                                connected = True
                                break  # Stop scanning other baud rates for this port
                        except UnicodeDecodeError:
                            # Response is not ascii, maybe binary protocol or noise
                            pass
                            
            except serial.SerialException:
                # Port is busy or cannot be opened
                print(f"  [ERROR] Could not open port {port} (might be in use by another program).")
                break
                
        if not connected:
            print(f"  No SCPI device responded on {port}.")
            
    print("\n==================================================")
    print("                  Scan Summary")
    print("==================================================")
    if instruments_found:
        for port, info in instruments_found.items():
            print(f"Port {port} -> {info['idn']} (Baudrate: {info['baudrate']})")
    else:
        print("No active SCPI instruments were detected.")
    print("==================================================")
    
    return instruments_found

if __name__ == "__main__":
    scan_instruments()
