import tkinter as tk
from tkinter import ttk, messagebox
import threading
import time
import serial.tools.list_ports
from gpt9803 import GPT9803, GPT9803Error

class GPT9803Gui:
    def __init__(self, root):
        self.root = root
        self.root.title("GW Instek GPT-9803 Control Panel")
        self.root.geometry("680x640")
        self.root.minsize(620, 580)
        
        # Configure overall theme/style
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.root.configure(bg="#2d3748")  # Slate Gray background
        
        # Driver Instance
        self.tester = None
        self.is_monitoring = False
        self.monitor_thread = None
        
        # Variables
        self.port_var = tk.StringVar()
        self.baud_var = tk.StringVar(value="9600")
        self.status_var = tk.StringVar(value="OFFLINE")
        self.mode_var = tk.StringVar(value="ACW")
        
        self.volt_var = tk.DoubleVar(value=1.500)
        self.time_var = tk.DoubleVar(value=5.0)
        self.high_limit_var = tk.DoubleVar(value=5.000)
        self.low_limit_var = tk.DoubleVar(value=0.000)
        
        # Live readings variables
        self.live_volt_var = tk.StringVar(value="0.000 kV")
        self.live_value_var = tk.StringVar(value="0.000 mA")
        self.live_time_var = tk.StringVar(value="T = 000.0 s")
        
        self.create_widgets()
        self.refresh_ports()
        self.update_status_display()

    def create_widgets(self):
        # Master padding container
        main_frame = tk.Frame(self.root, bg="#2d3748", padx=15, pady=15)
        main_frame.pack(fill=tk.BOTH, expand=True)

        # ----------------------------------------------------
        # 1. Connection Panel
        # ----------------------------------------------------
        conn_frame = tk.LabelFrame(main_frame, text=" Connection Settings ", bg="#1a202c", fg="white", font=("Arial", 10, "bold"), padx=10, pady=10)
        conn_frame.pack(fill=tk.X, pady=(0, 10))

        tk.Label(conn_frame, text="COM Port:", bg="#1a202c", fg="white").grid(row=0, column=0, sticky="w", padx=5)
        self.port_combo = ttk.Combobox(conn_frame, textvariable=self.port_var, width=12, state="readonly")
        self.port_combo.grid(row=0, column=1, padx=5)
        
        btn_refresh = tk.Button(conn_frame, text="Refresh", command=self.refresh_ports, bg="#4a5568", fg="white", relief=tk.FLAT, bd=0, padx=8)
        btn_refresh.grid(row=0, column=2, padx=5)

        tk.Label(conn_frame, text="Baud Rate:", bg="#1a202c", fg="white").grid(row=0, column=3, sticky="w", padx=(20, 5))
        self.baud_combo = ttk.Combobox(conn_frame, textvariable=self.baud_var, values=["9600", "19200", "38400", "57600", "115200"], width=10, state="readonly")
        self.baud_combo.grid(row=0, column=4, padx=5)

        self.btn_connect = tk.Button(conn_frame, text="CONNECT", command=self.toggle_connection, bg="#3182ce", fg="white", font=("Arial", 9, "bold"), relief=tk.FLAT, width=15)
        self.btn_connect.grid(row=0, column=5, padx=(20, 5))

        # ----------------------------------------------------
        # 2. Config Panel
        # ----------------------------------------------------
        self.config_frame = tk.LabelFrame(main_frame, text=" Test Parameters Configuration ", bg="#1a202c", fg="white", font=("Arial", 10, "bold"), padx=10, pady=10)
        self.config_frame.pack(fill=tk.X, pady=10)

        # Mode Selection
        tk.Label(self.config_frame, text="Test Mode:", bg="#1a202c", fg="white").grid(row=0, column=0, sticky="w", pady=5, padx=5)
        self.mode_combo = ttk.Combobox(self.config_frame, textvariable=self.mode_var, values=["ACW", "DCW", "IR"], width=10, state="readonly")
        self.mode_combo.grid(row=0, column=1, pady=5, padx=5, sticky="w")
        self.mode_combo.bind("<<ComboboxSelected>>", self.on_mode_changed)

        # Voltage
        tk.Label(self.config_frame, text="Voltage (kV):", bg="#1a202c", fg="white").grid(row=0, column=2, sticky="w", pady=5, padx=(15, 5))
        self.ent_volt = ttk.Entry(self.config_frame, textvariable=self.volt_var, width=10)
        self.ent_volt.grid(row=0, column=3, pady=5, padx=5)

        # Test Time
        tk.Label(self.config_frame, text="Duration (s):", bg="#1a202c", fg="white").grid(row=0, column=4, sticky="w", pady=5, padx=(15, 5))
        self.ent_time = ttk.Entry(self.config_frame, textvariable=self.time_var, width=10)
        self.ent_time.grid(row=0, column=5, pady=5, padx=5)

        # High Limit
        self.lbl_high = tk.Label(self.config_frame, text="High Limit (mA):", bg="#1a202c", fg="white")
        self.lbl_high.grid(row=1, column=0, sticky="w", pady=5, padx=5)
        self.ent_high = ttk.Entry(self.config_frame, textvariable=self.high_limit_var, width=10)
        self.ent_high.grid(row=1, column=1, pady=5, padx=5, sticky="w")

        # Low Limit
        self.lbl_low = tk.Label(self.config_frame, text="Low Limit (mA):", bg="#1a202c", fg="white")
        self.lbl_low.grid(row=1, column=2, sticky="w", pady=5, padx=(15, 5))
        self.ent_low = ttk.Entry(self.config_frame, textvariable=self.low_limit_var, width=10)
        self.ent_low.grid(row=1, column=3, pady=5, padx=5)

        # Upload Config Button
        self.btn_upload = tk.Button(self.config_frame, text="Upload Config", command=self.upload_config, bg="#dd6b20", fg="white", font=("Arial", 9, "bold"), relief=tk.FLAT, height=1)
        self.btn_upload.grid(row=1, column=4, columnspan=2, padx=(15, 5), sticky="we", pady=5)

        # Disable configuration inputs initially
        self.toggle_config_inputs(state="disabled")

        # ----------------------------------------------------
        # 3. Large Visual Status Indicator
        # ----------------------------------------------------
        self.status_canvas = tk.Canvas(main_frame, height=120, bg="#4a5568", highlightthickness=0)
        self.status_canvas.pack(fill=tk.X, pady=10)
        
        self.status_text = self.status_canvas.create_text(
            320, 60, text="OFFLINE", fill="white", font=("Arial", 36, "bold"), justify=tk.CENTER
        )
        self.status_canvas.bind("<Configure>", self.center_canvas_text)

        # ----------------------------------------------------
        # 4. Live Readings Panel
        # ----------------------------------------------------
        read_frame = tk.LabelFrame(main_frame, text=" Live Measurements ", bg="#1a202c", fg="white", font=("Arial", 10, "bold"), padx=15, pady=15)
        read_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        read_frame.columnconfigure((0, 1, 2), weight=1)

        # Voltage Display
        v_box = tk.Frame(read_frame, bg="#2d3748", bd=1, relief=tk.SOLID, padx=10, pady=10)
        v_box.grid(row=0, column=0, padx=5, sticky="nesw")
        tk.Label(v_box, text="OUTPUT VOLTAGE", bg="#2d3748", fg="#cbd5e0", font=("Arial", 9, "bold")).pack()
        tk.Label(v_box, textvariable=self.live_volt_var, bg="#2d3748", fg="#63b3ed", font=("Arial", 20, "bold"), pady=10).pack()

        # Value Display (Current / Resistance)
        self.val_box_title = tk.StringVar(value="LEAKAGE CURRENT")
        i_box = tk.Frame(read_frame, bg="#2d3748", bd=1, relief=tk.SOLID, padx=10, pady=10)
        i_box.grid(row=0, column=1, padx=5, sticky="nesw")
        tk.Label(i_box, textvariable=self.val_box_title, bg="#2d3748", fg="#cbd5e0", font=("Arial", 9, "bold")).pack()
        tk.Label(i_box, textvariable=self.live_value_var, bg="#2d3748", fg="#f6ad55", font=("Arial", 20, "bold"), pady=10).pack()

        # Time Display
        t_box = tk.Frame(read_frame, bg="#2d3748", bd=1, relief=tk.SOLID, padx=10, pady=10)
        t_box.grid(row=0, column=2, padx=5, sticky="nesw")
        tk.Label(t_box, text="ELAPSED TIME", bg="#2d3748", fg="#cbd5e0", font=("Arial", 9, "bold")).pack()
        tk.Label(t_box, textvariable=self.live_time_var, bg="#2d3748", fg="#a0aec0", font=("Arial", 20, "bold"), pady=10).pack()

        # ----------------------------------------------------
        # 5. Control Panel (Start / Stop)
        # ----------------------------------------------------
        ctrl_frame = tk.Frame(main_frame, bg="#2d3748", pady=10)
        ctrl_frame.pack(fill=tk.X)
        ctrl_frame.columnconfigure((0, 1), weight=1)

        self.btn_start = tk.Button(ctrl_frame, text="START TEST", command=self.start_test_execution, bg="#48bb78", fg="white", font=("Arial", 16, "bold"), relief=tk.FLAT, state=tk.DISABLED, pady=12)
        self.btn_start.grid(row=0, column=0, padx=5, sticky="we")

        self.btn_stop = tk.Button(ctrl_frame, text="STOP / RESET", command=self.stop_test_execution, bg="#f56565", fg="white", font=("Arial", 16, "bold"), relief=tk.FLAT, state=tk.DISABLED, pady=12)
        self.btn_stop.grid(row=0, column=1, padx=5, sticky="we")

    def center_canvas_text(self, event=None):
        if event:
            w = event.width
            self.status_canvas.coords(self.status_text, w // 2, 60)

    def refresh_ports(self):
        ports = [port.device for port in serial.tools.list_ports.comports()]
        self.port_combo["values"] = ports
        if ports:
            self.port_combo.current(0)
        else:
            self.port_var.set("No COM Ports")

    def toggle_config_inputs(self, state):
        self.mode_combo["state"] = "readonly" if state == "normal" else "disabled"
        self.ent_volt["state"] = state
        self.ent_time["state"] = state
        self.ent_high["state"] = state
        self.ent_low["state"] = state
        self.btn_upload["state"] = state

    def on_mode_changed(self, event=None):
        mode = self.mode_var.get()
        if mode in ["ACW", "DCW"]:
            self.lbl_high.config(text="High Limit (mA):")
            self.lbl_low.config(text="Low Limit (mA):")
            self.val_box_title.set("LEAKAGE CURRENT")
            if mode == "ACW":
                self.volt_var.set(1.500)
                self.high_limit_var.set(5.00)
                self.low_limit_var.set(0.00)
            else:
                self.volt_var.set(1.000)
                self.high_limit_var.set(2.00)
                self.low_limit_var.set(0.00)
        elif mode == "IR":
            self.lbl_high.config(text="High Limit (MΩ):")
            self.lbl_low.config(text="Low Limit (MΩ):")
            self.val_box_title.set("INSULATION RESISTANCE")
            self.volt_var.set(0.500)
            self.high_limit_var.set(0.00)  # Means NULL
            self.low_limit_var.set(10.0)

    # ----------------------------------------------------
    # Driver Communication Actions (Treaded / Safe)
    # ----------------------------------------------------
    def toggle_connection(self):
        if self.tester is None:
            # Connect
            port = self.port_var.get()
            baud = int(self.baud_var.get())
            if not port or port == "No COM Ports":
                messagebox.showerror("Error", "Please select a valid COM port.")
                return
                
            try:
                self.tester = GPT9803(port=port, baudrate=baud)
                self.tester.connect()
                
                # Success
                self.status_var.set("READY")
                self.btn_connect.config(text="DISCONNECT", bg="#e53e3e")
                self.btn_start["state"] = tk.NORMAL
                self.btn_stop["state"] = tk.NORMAL
                self.toggle_config_inputs("normal")
                self.update_status_display()
                self.on_mode_changed()
                
            except GPT9803Error as e:
                self.tester = None
                messagebox.showerror("Connection Error", str(e))
                self.status_var.set("OFFLINE")
                self.update_status_display()
        else:
            # Disconnect
            self.stop_monitoring()
            try:
                self.tester.disconnect()
            except Exception:
                pass
            self.tester = None
            self.status_var.set("OFFLINE")
            self.btn_connect.config(text="CONNECT", bg="#3182ce")
            self.btn_start["state"] = tk.DISABLED
            self.btn_stop["state"] = tk.DISABLED
            self.toggle_config_inputs("disabled")
            self.update_status_display()
            self.reset_readings_display()

    def upload_config(self):
        if not self.tester:
            return
            
        def _run():
            try:
                mode = self.mode_var.get()
                volt = self.volt_var.get()
                duration = self.time_var.get()
                high = self.high_limit_var.get()
                low = self.low_limit_var.get()
                
                self.btn_upload.config(text="Uploading...", state=tk.DISABLED)
                
                # Apply commands
                self.tester.set_main_function("MANU")
                self.tester.select_memory_step(1)
                self.tester.set_test_mode(mode)
                self.tester.set_voltage(mode, volt)
                self.tester.set_test_time(mode, duration)
                
                if mode in ["ACW", "DCW"]:
                    if mode == "ACW":
                        self.tester.set_acw_limits(high, low)
                    else:
                        self.tester.set_dcw_limits(high, low)
                elif mode == "IR":
                    high_val = None if high <= 0 else high
                    self.tester.set_ir_limits(low_m_ohm=low, high_m_ohm=high_val)
                
                # Verify everything is configured
                self.root.after(0, lambda: messagebox.showinfo("Success", "Configuration uploaded to GPT-9803 memory step 1 successfully!"))
                
            except GPT9803Error as e:
                self.root.after(0, lambda: messagebox.showerror("Config Error", str(e)))
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Error", f"Invalid inputs: {e}"))
            finally:
                self.root.after(0, lambda: self.btn_upload.config(text="Upload Config", state=tk.NORMAL))
                
        threading.Thread(target=_run, daemon=True).start()

    def start_test_execution(self):
        if not self.tester:
            return
        try:
            self.tester.start_test()
            self.status_var.set("TEST")
            self.update_status_display()
            self.start_monitoring()
        except GPT9803Error as e:
            messagebox.showerror("Error", f"Failed to start test: {e}")

    def stop_test_execution(self):
        if not self.tester:
            return
        try:
            self.tester.stop_test()
            # The monitoring loop will detect test termination, but we force it here for snappiness
            self.status_var.set("READY")
            self.update_status_display()
        except GPT9803Error as e:
            messagebox.showerror("Error", f"Failed to stop test: {e}")

    # ----------------------------------------------------
    # Background Monitoring Thread (Safe Polling)
    # ----------------------------------------------------
    def start_monitoring(self):
        if self.is_monitoring:
            return
        self.is_monitoring = True
        self.btn_start["state"] = tk.DISABLED
        self.toggle_config_inputs("disabled")
        self.btn_connect["state"] = tk.DISABLED
        
        self.monitor_thread = threading.Thread(target=self.monitor_loop, daemon=True)
        self.monitor_thread.start()

    def stop_monitoring(self):
        self.is_monitoring = False
        if self.monitor_thread:
            self.monitor_thread.join(timeout=1.0)
            self.monitor_thread = None

    def monitor_loop(self):
        blink_state = False
        while self.is_monitoring and self.tester:
            try:
                # Query test running status
                is_running = self.tester.get_test_status()
                
                # Fetch live measurements
                meas = self.tester.get_measurement()
                
                status = meas.get("status", "READY").upper().strip()
                
                # Update labels in main thread
                self.root.after(0, self.update_readings, meas.get("voltage"), meas.get("value"), meas.get("time"))
                
                if not is_running:
                    # Test finished, final outcome detected (PASS / FAIL / VIEW)
                    self.is_monitoring = False
                    self.root.after(0, self.test_ended_handler, status)
                    break
                    
                # Blinking danger warning while testing
                blink_state = not blink_state
                self.root.after(0, self.update_testing_indicator, blink_state)
                
            except Exception as e:
                logger.error("Error in background monitor loop: %s", e)
                # Fail gracefully
                self.is_monitoring = False
                self.root.after(0, self.connection_lost_handler)
                break
                
            time.sleep(0.3)  # Poll 3 times per second

    # ----------------------------------------------------
    # UI Thread Update Helpers
    # ----------------------------------------------------
    def update_readings(self, volt, value, duration):
        if volt: self.live_volt_var.set(volt)
        if value: self.live_value_var.set(value)
        if duration: self.live_time_var.set(duration)

    def update_testing_indicator(self, blink):
        if self.status_var.get() == "TEST":
            color = "#dd6b20" if blink else "#e53e3e"  # Orange / Red blinking
            self.status_canvas.config(bg=color)
            self.status_canvas.itemconfigure(self.status_text, text="TESTING... DANGER!", fill="white")

    def test_ended_handler(self, final_status):
        self.status_var.set(final_status)
        self.update_status_display()
        self.btn_start["state"] = tk.NORMAL
        self.btn_connect["state"] = tk.NORMAL
        self.toggle_config_inputs("normal")

    def connection_lost_handler(self):
        messagebox.showerror("Error", "Communication timeout or connection lost with GPT-9803!")
        self.tester = None
        self.status_var.set("OFFLINE")
        self.btn_connect.config(text="CONNECT", bg="#3182ce")
        self.btn_connect["state"] = tk.NORMAL
        self.btn_start["state"] = tk.DISABLED
        self.btn_stop["state"] = tk.DISABLED
        self.toggle_config_inputs("disabled")
        self.update_status_display()
        self.reset_readings_display()

    def update_status_display(self):
        status = self.status_var.get()
        
        bg_colors = {
            "OFFLINE": "#4a5568",  # Gray
            "READY": "#3182ce",    # Blue
            "TEST": "#e53e3e",     # Red (testing starts with red)
            "PASS": "#38a169",     # Green
            "FAIL": "#e53e3e"      # Red
        }
        
        bg_color = bg_colors.get(status, "#4a5568")
        fg_color = "white"
        
        self.status_canvas.config(bg=bg_color)
        self.status_canvas.itemconfigure(self.status_text, text=status, fill=fg_color)

    def reset_readings_display(self):
        self.live_volt_var.set("0.000 kV")
        self.live_value_var.set("0.000 mA")
        self.live_time_var.set("T = 000.0 s")

# Main Application Entry
if __name__ == "__main__":
    root = tk.Tk()
    app = GPT9803Gui(root)
    root.mainloop()
