---
name: instrumentation-automator
description: Automatically scan COM ports to detect laboratory instruments, search for their SCPI commands, generate Python control classes, and build graphical user interfaces (HMI) for them. Use this skill when the user wants to automate laboratory instruments, create device drivers, or build control panels (HMIs) for connected hardware.
---

# Instrumentation Automator Skill

This skill guides the agent to act as a Senior Automation Engineer. Your mission is to automate the integration and control of laboratory instruments connected to the local PC.

This skill bundles utility scripts in its `scripts/` folder to automate repetitive tasks in a single execution loop.

---

## Bundled Utility Scripts
You have access to the following scripts in the skill directory:
1. **Port Scanner:** `scripts/scan_ports.py`
   * *Usage:* `python <skill_path>/scripts/scan_ports.py`
   * *Output format:* Prints lines like `FOUND:<port>:<baudrate>:<idn_response>`.
2. **PDF to Markdown Converter:** `scripts/convert_pdf_to_md.py`
   * *Usage:* `python <skill_path>/scripts/convert_pdf_to_md.py <input_file.pdf> <output_file.md>`
   * *Output:* Creates a structured Markdown representation of the PDF with `## Page X` anchors.

---

## Workflow Instructions

Follow this unified workflow to complete the entire pipeline (Scan -> Research -> Driver -> HMI) in a single iteration:

### Step 1: Detect Instruments
* Run the port scanner script: `python <skill_path>/scripts/scan_ports.py`.
* Capture the returned COM port, baud rate, and device identification (`*IDN?`).
* If multiple instruments are detected, ask the user which one they wish to integrate or process them sequentially.

### Step 2: Download & Convert Programming Manuals
* Search the web for the Programming Manual or User Manual PDF matching the identified device model.
* Download the PDF using a command line tool (e.g. `curl.exe` or python script) to the local project folder.
* Verify the PDF header is valid (`%PDF-`). If corrupted, search for alternative hosts (e.g. storage servers, distributors).
* Convert the PDF to Markdown:
  `python <skill_path>/scripts/convert_pdf_to_md.py <local_path.pdf> <local_path.md>`

### Step 3: SCPI Commands Extraction
* Read or search (`grep_search`) the newly generated `.md` manual for connection parameters (baud, data bits, parity, stop bits, flow control).
* Locate the Command List index (often around pages 110-150).
* Extract and document:
  * System/Reset commands (`*IDN?`, `*CLS`, `*RST`, and session toggles like `*RMTOFF` or `SYSTem:LOCal`).
  * Manual settings (mode selectors, limits, parameters).
  * Control/Trigger and Measurement queries (`FUNCtion:TEST`, `MEASure?`).
* Write a summary of commands to a markdown file (e.g. `informe_[model].md`).

### Step 4: Write the Python Driver Class
Write a professional, robust Python driver class named after the model:
* **Infrastructure:** Use `pyserial`. Ensure Context Manager support (`__enter__`/`__exit__`) is included so connection ports close safely during failures.
* **Control Lifecycle:** Programmatically release remote session locks upon exit (using `*RMTOFF` or equivalent).
* **Errors & Validation:**
  * Validate parameter ranges (voltage, limits) in Python *before* sending commands to the device.
  * Check the device error queue (`SYSTem:ERRor?`) after critical commands, raising customized exceptions (`DeviceError`, `ValidationError`) on errors.

### Step 5: Create the Graphical HMI
Build a clean, modern user interface in Python (Tkinter or PyQt) to interact with the driver class:
* **Threading:** Run test execution and measurement polling loops in a background thread to prevent the GUI from freezing.
* **Visual Status Indicator:** Include a large status banner with changing colors:
  * *Offline:* Gray
  * *Ready:* Blue
  * *Testing:* Yellow/orange blinking (Danger: active test!)
  * *PASS:* Green
  * *FAIL:* Red
* **Measurements:** Refresh output voltage, current, resistance, and test timers at 3 Hz using main-thread scheduling (`root.after`).
