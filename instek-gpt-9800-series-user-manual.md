# Manual: instek-gpt-9800-series-user-manual.pdf
*Converted automatically from PDF to Markdown.*

---

## Page 1

Electrical Safety Tester
GPT-9000 / GPT-9000A Series
USER MANUAL
GW INSTEK PART NO. 82PT-90000EF1
ISO-9001 CERTIFIED MANUFACTURER

---

## Page 2

This manual contains proprietary information, which is protected by
copyright. All rights are reserved. No part of this manual may be
photocopied, reproduced or translated to another language without
prior written consent of Good Will company.
The information in this manual was correct at the time of printing.
However, Good Will continues to improve products and reserves the
rights to change specification, equipment, and maintenance
procedures at any time without notice.
Good Will Instrument Co., Ltd.
No. 7-1, Jhongsing Rd., Tucheng Dist., New Taipei City 236, Taiwan.

---

## Page 3

Table of Contents
3
Table of Contents
SAFETY INSTRUCTIONS ................................................... 5
GETTING STARTED ........................................................... 9
GPT-9000/9000A Series Overview ........ 10
Appearance .......................................... 15
Set Up .................................................. 23
OPERATION .................................................................... 30
Menu Tree ............................................ 32
Test Lead Connection ........................... 36
ACW, DCW, IR and GB Manual Testing . 38
Special MANU Test Mode (000) ........... 76
Automatic Tests ................................... 81
Common Utility Settings ...................... 98
EXTERNAL CONTROL .................................................... 105
External Control Overview .................. 106
REMOTE CONTROL ....................................................... 112
Interface Configuration ...................... 113
Command Syntax ............................... 117
Command List ................................... 120
Error Messages .................................. 161
FAQ ............................................................................... 162
APPENDIX ..................................................................... 164
Fuse Replacement .............................. 164
Test Errors ......................................... 165
GPT-9000/9000A Specifications ......... 167
GPT-9801/9802/9803 Dimensions ..... 174

---

## Page 4

GPT-9000/9000A Series User Manual
4
GPT-9804 Dimensions ....................... 175
GPT-9903 Dimensions ....................... 176
GPT-9904 Dimensions ....................... 177
GPT-9901A/9902A/9903A Dimensions 178
Declaration of Conformity (9800 ........ 179
Declaration of Conformity (GPT ......... 180
INDEX ............................................................................ 181

---

## Page 5

SAFETY INSTRUCTIONS
5
SAFETY INSTRUCTIONS
This chapter contains important safety
instructions that you must follow during
operation and storage. Read the following before
any operation to ensure your safety and to keep
the instrument in the best possible condition.
Safety Symbols
These safety symbols may appear in this manual or on the
instrument.
WARNING
Warning: Identifies conditions or practices that
could result in injury or loss of life.
CAUTION
Caution: Identifies conditions or practices that
could result in damage to the instrument or to
other properties.
DANGER High Voltage
Attention Refer to the Manual
Protective Conductor Terminal
Frame or Chassis Terminal
Earth (ground) Terminal

---

## Page 6

GPT-9000/9000A Series User Manual
6
Do not dispose electronic equipment as unsorted
municipal waste. Please use a separate collection
facility or contact the supplier from which this
instrument was purchased.
Safety Guidelines
General
Guideline
CAUTION
 Do not place any heavy object on the
instrument.
 Avoid severe impact or rough handling that
leads to damaging the instrument.
 Do not discharge static electricity to the
instrument.
 Use only mating connectors, not bare wires, for
the terminals.
 Do not block the cooling fan opening.
 Do not disassemble the GPT-9000/GPT-9000A
unless you are qualified.
(Measurement categories) EN 61010-1:2010 specifies the
measurement categories and their requirements as follows. The
GPT-9000/GPT-9000A does not fall under category II, III or IV.
 Measurement category IV is for measurement performed at the
source of low-voltage installation.
 Measurement category III is for measurement performed in the
building installation.
 Measurement category II is for measurement performed on the
circuits directly connected to the low voltage installation.
Power Supply
WARNING
 AC Input voltage range:
100/120/220/230VAC ±10%
 Frequency: 50Hz/60Hz
 To avoid electrical shock connect the protective
grounding conductor of the AC power cord to
an earth ground.

---

## Page 7

SAFETY INSTRUCTIONS
7
Cleaning the
GPT-9000/
GPT-9000A
 Disconnect the power cord before cleaning.
 Use a soft cloth dampened in a solution of mild
detergent and water. Do not spray any liquid.
 Do not use chemicals containing harsh material
such as benzene, toluene, xylene, and acetone.
Operation
Environment
 Location: Indoor, no direct sunlight, dust free,
almost non-conductive pollution (Note below)
 Relative Humidity: ≤ 70% (no condensation)
 Altitude: < 2000m
 Temperature: 0˚C~40˚C
(Pollution Degree) EN 61010-1:2010 specifies the pollution degrees
and their requirements as follows. The GPT-9000/GPT-9000A falls
under degree 2.
Pollution refers to “addition of foreign matter, solid, liquid, or
gaseous (ionized gases), that may produce a reduction of dielectric
strength or surface resistivity”.
 Pollution degree 1: No pollution or only dry, non-conductive
pollution occurs. The pollution has no influence.
 Pollution degree 2: Normally only non-conductive pollution
occurs. Occasionally, however, a temporary conductivity caused
by condensation must be expected.
 Pollution degree 3: Conductive pollution occurs, or dry, non-
conductive pollution occurs which becomes conductive due to
condensation which is expected. In such conditions, equipment
is normally protected against exposure to direct sunlight,
precipitation, and full wind pressure, but neither temperature
nor humidity is controlled.
Storage
environment
 Location: Indoor
 Temperature: -10°C to 70°C
 Relative Humidity: ≤ 85% (no condensation)
Disposal
Do not dispose this instrument as unsorted
municipal waste. Please use a separate collection
facility or contact the supplier from which this
instrument was purchased. Please make sure
discarded electrical waste is properly recycled to
reduce environmental impact.

---

## Page 8

GPT-9000/9000A Series User Manual
8
Power cord for the United Kingdom
When using the safety tester in the United Kingdom, make sure the
power cord meets the following safety instructions.
NOTE: This lead/appliance must only be wired by competent persons
WARNING: THIS APPLIANCE MUST BE EARTHED
IMPORTANT: The wires in this lead are coloured in accordance with the
following code:
Green/ Yellow:
Earth
Blue:
Neutral
Brown:
Live (Phase)
As the colours of the wires in main leads may not correspond with
the coloured marking identified in your plug/appliance, proceed
as follows:
The wire which is coloured Green & Yellow must be connected to
the Earth terminal marked with either the letter E, the earth symbol
or coloured Green/Green & Yellow.
The wire which is coloured Blue must be connected to the terminal
which is marked with the letter N or coloured Blue or Black.
The wire which is coloured Brown must be connected to the
terminal marked with the letter L or P or coloured Brown or Red.
If in doubt, consult the instructions provided with the equipment
or contact the supplier.
This cable/appliance should be protected by a suitably rated and
approved HBC mains fuse: refer to the rating information on the
equipment and/or user instructions for details. As a guide, a cable
of 0.75mm2 should be protected by a 3A or 5A fuse. Larger
conductors would normally require 13A types, depending on the
connection method used.
Any exposed wiring from a cable, plug or connection that is
engaged in a live socket is extremely hazardous. If a cable or plug is
deemed hazardous, turn off the mains power and remove the cable,
any fuses and fuse assemblies. All hazardous wiring must be
immediately destroyed and replaced in accordance to the above
standard.

---

## Page 9

GETTING STARTED
9
GETTING STARTED
This chapter describes the safety tester in a
nutshell, including its main features and front /
rear panel introduction. After going through the
overview, please read the safety considerations in
the Set Up chapter.
POWER
START
STOP
REMOTE
MANU/AUTO
EDIT/SAVE
UTILITY
ESC
PAGE
GPT-9803
Tester
HIGH  VOLTAGE
CAUTION
5.0 kVAC   MAX.
6.0 kVDC   MAX.
AC / DC  Withstanding  Voltage /
Insulation  Resistance
RETURN
PASS
FAIL
READY
TEST
GPT-9000/9000A Series Overview .................................... 10
Series lineup ............................................................................................. 10
Model Overview ...................................................................................... 11
Main Features .......................................................................................... 11
Accessories ............................................................................................... 12
Package Contents .................................................................................... 14
Appearance ..................................................................... 15
GPT-9801/9802/9803/9901A/9902A/9903/9903A Front Panel ...... 15
GPT-9804/9904 Front Panel ................................................................... 15
GPT-9801/9802/9803/9804 Rear Panels .............................................. 19
GPT-9901A/9902A/9903/9903A Rear Panel ...................................... 19
GPT-9904 Rear Panel ............................................................................... 20
Set Up ............................................................................. 23
Line Voltage Connection and Power Up ............................................. 23
Installing the Optional GPIB Card ........................................................ 25
Workplace Precautions ........................................................................... 26
Operating Precautions ............................................................................ 27
Basic Safety Checks ................................................................................. 29

---

## Page 10

GPT-9000/9000A Series User Manual
10
GPT-9000/9000A Series Overview
Series lineup
The GPT-9000/9000A Series Safety Testers are AC/DC
withstanding voltage, insulation resistance and ground bond safety
testers.
The GPT-9801/9901A are AC withstanding voltage testers, the
GPT-9802/9902A are AC/DC withstanding voltage testers and the
GPT-9803/9903/9903A are AC/DC withstanding voltage and
insulation resistance testers. The GPT-9804 & GPT-9904 include all
the test functions of the other models as well as ground bond
testing. All models can operate at up to 5kVAC for AC
withstanding voltage testing and at up to 6kVDC for DC
withstanding voltage testing (excluding the GPT-9801/9901A).
For the GPT-99XX/99XXA models, the testing terminals are also
mirrored on the rear panel for added safety and for more
permanent safety testing environments. They also include an
innovative sweep function to view test results as a graph.
The GPT-9000/9000A Series can store up to 100 manual tests, as
well as run up to 16 manual tests sequentially as an automatic test,
allowing the safety testers to accommodate any number of safety
standards, including IEC, EN, UL, CSA, GB, JIS and others.
Note: Throughout this user manual, the terms ACW, DCW, IR and
GB refer to AC Withstanding, DC Withstanding, Insulation
Resistance and Ground Bond testing, respectively. GPT-9000 refers
to any of the GPT-98XX or GPT-99XX models, GPT-9000A refers to
any of the GPT-99XXA models.

---

## Page 11

GETTING STARTED
11
Model Overview
Model name
ACW
DCW
IR
GB
Sweep
GPT-9801

GPT-9802


GPT-9803



GPT-9804




GPT-9901A


GPT-9902A



GPT-9903




GPT-9903A




GPT-9904





Main Features
Performance
 ACW: 5kVAC
 DCW: 6kVDC
 IR: 50V~1000V (50V steps)*
 GB:  3A~30A (GPT-98XX);
3A~32A (GPT-99XX)
* The GPT-99XX/99XXA also includes an extra
+125V test point

---

## Page 12

GPT-9000/9000A Series User Manual
12
Features
 Ramp up time control
 Safety discharge
 100 test conditions (MANU mode)
 100 automatic tests (AUTO mode)
 Over temperature, voltage and current
protection
 Pass, Fail, Test, High Voltage and Ready
indicators
 PWM output (90% efficiency, increased
reliability)
 Interlock (configurable)
 Sweep Function
 Rear panel output (GPT-9000 series only)
Interface
 Remote control start/stop interface terminal
 RS232/USB interface for programming
 Optional GPIB interface for programming
 Signal I/O port for pass/fail/test monitoring
and start/stop control/interlock
Accessories
Standard
Accessories
Part number
Description
GHT-114 x1
Test lead
Region dependent
Power cord
GTL-115 x1
GB Test leads
(GPT-9804/9904 only)
N/A
Remote terminal male plug
N/A
Interlock key

---

## Page 13

GETTING STARTED
13
Optional
Accessories
Part number
Description
GHT-205
High Voltage Test Probe
GHT-113
High Voltage Test Pistol
GTL-232
RS232C cable
GTL-248
GPIB cable
GTL-247
USB cable
GRA-417
Rack Adapter Panel
(19”, 4U)
(GPT-9801/9802/9803/
9804/9901A/9902A/9903A
only)
Options
Part number
Description
Opt.01 GPIB Interface
GPIB module

---

## Page 14

GPT-9000/9000A Series User Manual
14
Package Contents
Check the contents before using the GPT-9000/GPT-9000A.
Opening the box
Contents
(single unit)
 GPT-9000/9000A unit
 Quick Start guide
 User manual CD
 CTC (Calibration
Traceable Certificate)
 Power cord x1 (region
dependent)
 GHT-114 test leads x1
 GTL-115 test leads x1
(GPT-9804/9904)
 Remote terminal male
plug
 Interlock key
Note
Keep the packaging, including the box, polystyrene
foam and plastic envelopes should the need arise
to return the unit to GW Instek.

---

## Page 15

GETTING STARTED
15
Appearance
GPT-9801/9802/9803/9901A/9902A/9903/9903A
Front Panel
POWER
START
STOP
REMOTE
MANU/AUTO
EDIT/SAVE
UTILITY
ESC
PAGE
GPT-9803
Tester
HIGH  VOLTAGE
CAUTION
5.0 kVAC   MAX.
6.0 kVDC   MAX.
AC / DC  Withstanding  Voltage /
Insulation  Resistance
RETURN
PASS
FAIL
READY
TEST
PASS/FAIL indicators
Directional keys
Function keys
HIGH VOLTAGE
indicator
RETURN
terminal
REMOTE terminal
STOP button
START button
POWER
button
Display
Scroll wheel
Configuration keys
READY indicator
TEST indicator
HIGH VOLTAGE
output terminal
GPT-9804/9904 Front Panel
GB Rx
SENSE  H
SOURCE  H
SENSE  L
SOURCE  L
RETURN
HI-POT
IR
SOURCE L
SENSE L &
RETURN Terminal
SENSE H
SOURCE H

---

## Page 16

GPT-9000/9000A Series User Manual
16
Display
240 X 64 dot matrix display (LCD)
Function keys
The function keys correspond to the soft-keys
directly above on the main display.
Pass/Fail
indicators
PASS
FAIL
The PASS and FAIL indicators
light up upon a PASS or FAIL test
result at the end of a manual test
or automatic test.
ESC key
ESC
The ESC key is used to exit out of
a menu or cancel a setting.
PAGE key
PAGE
The PAGE key is used to view
automatic test information and
test results.
Directional arrow
keys
The directional arrow keys are
used to navigate menus and
parameter settings.
READY indicator
READY
The READY indicator is lit when
the tester is ready to begin testing.
The STOP button is used to put
the tester into READY status.
TEST indicator
TEST
The TEST indicator is lit when a
test is on. The START button is
used to put the tester into TEST
status.
HIGH VOLTAGE
indicator
HIGH  VOLTAGE
CAUTION
5.0 kVAC   MAX.
6.0 kVDC   MAX.
The HIGH VOLTAGE indicator
will light up when an output
terminal is active. Only after the
test has finished or stopped will
the indicator turn off.

---

## Page 17

GETTING STARTED
17
HIGH VOLTAGE
output terminal
HIGH  VOLTAGE
C U
O
5.0 kVAC   MAX.
6.0 kVDC   MAX.
The HIGH VOLTAGE terminal
output is used for outputting the
testing voltage. The terminal is
recessed for safety. This terminal
is used in conjunction with the
RETURN terminal.
WARNING
USE EXTREME CAUTION.
Do not touch the HIGH VOLTAGE terminal
during testing.
RETURN terminal All models except
GPT-9804/9904
RETURN
The RETURN terminal is
used for IR, DCW and ACW
tests.
RETURN, SENSE
and SOURCE
terminals
GPT-9804/9904
SOURCE  H
SENSE  H
SOURCE  L
SENSE  L
GB Rx
RETURN
HI-POT
IR
The RETURN terminal is
used for IR, DCW and ACW
tests.
The SOURCE H, SOURCE L,
SENSE H and SENSE L
terminals are used for GB
tests.
Scroll wheel
The scroll wheel is used to edit
parameter values.
UTILITY key
UTILITY
Used to enter the MANU Utility or
Common Utility menu.

---

## Page 18

GPT-9000/9000A Series User Manual
18
EDIT/SAVE key
EDIT/SAVE
Used to start editing
MANU/AUTO tests as well as
save settings and parameters.
MANU/AUTO
key
MANU/AUTO
The MANU/AUTO key is used to
select manual tests (MANU) or
automatic tests (AUTO).
REMOTE
terminal
REMOTE
The REMOTE terminal is used to
connect to a remote controller.
STOP button
STOP
The STOP button is used to
stop/cancel tests. The STOP
button will also put the safety
tester in the READY status to
begin testing.
START button
START
The START button is used to start
tests.
The START button can be used to
start tests when the tester is in the
READY status. Pressing the
START button will put the tester
in the TEST status.
POWER switch
POWER
Turns the power on. The safety
tester will always start up with the
last test setting from when the
instrument was last powered
down.

---

## Page 19

GETTING STARTED
19
GPT-9801/9802/9803/9804 Rear Panels
SIGNAL I/O
USB A port
RS232 port
Fan
Fuse selector
Line voltage
Optional GPIB port
GND
TO  AVOID  ELECTRIC  SHOCK  THE  POWER  CORD
PROTECTIVE  GROUNDING  CONDUCTOR  MUST  BE
ONLY  WITH  SPECIFIED  TYPE  AND  RATED  FUSE
.
NO  OPERATOR  SERVICEABLE  COMPONENTS  INSIDE
.
DO  NOT  REMOVE  COVERS REFER  SERVICING  TO
FOR  CONTINUED  FIRE  PROTECTION
.
REPLACE
CONNECTED  TO  GROUND .
QUALIFIED  PERSONNEL .
WARNING
AC
LINE VOLTAGE
100V
230V
220V
120V
SELECTION
207~250V
RANGE
90~110V
198~242V
108~132V
(50/60 Hz)
T 5A
250V
FUSE
POWER  MAX.
500VA
GND
SIGNAL  I / O
RS232
SER. NO .  LB
ENSURE THE POWER IS REMOVED FROM
THE INSTRUMENT BEFORE REPLACING THE FUSE
GPIB
T 2.5A
250V
GPT-9901A/9902A/9903/9903A Rear Panel
TO  AVOID  ELECTRIC  SHOCK  THE  POWER  CORD
PROTECTIVE  GROUNDING  CONDUCTOR  MUST  BE
ONLY  WITH  SPECIFIED  TYPE  AND  RATED  FUSE.
NO  OPERATOR  SERVICEABLE  COMPONENTS  INSIDE.
DO  NOT  REMOVE  COVERS.  REFER  SERVICING  TO
FOR  CONTINUED  FIRE  PROTECTION.  REPLACE
CONNECTED  TO  GROUND.
QUALIFIED  PERSONNEL.
WARNING
AC
LINE VOLTAGE
100V
230V
220V
120V
SELECTION
207~250V
RANGE
90~110V
198~242V
108~132V
(50/60Hz)
250V
250V
T 10A
FUSE
T 6.3A
MAX.
1000VA
GND
ENSURE THE POWER IS REMOVED FROM
THE INSTRUMENT BEFORE REPLACING THE FUSE
POWER
SIGNAL  I / O
RS232
GPIB
HIGH  VOLTAGE
CAUTION
MAX.
6.0 kVDC
5.0 kVAC
RETURN
SER. NO.  LB
Signal I/O, RS232
& USB port
Fan vents
Fuse selector
Line voltage
Optional GPIB port
High voltage terminal
GND
Return
terminal

---

## Page 20

GPT-9000/9000A Series User Manual
20
GPT-9904 Rear Panel
TO  AVOID  ELECTRIC  SHOCK  THE  POWER  CORD
PROTECTIVE  GROUNDING  CONDUCTOR  MUST  BE
ONLY  WITH  SPECIFIED  TYPE  AND  RATED  FUSE.
NO  OPERATOR  SERVICEABLE  COMPONENTS  INSIDE.
DO  NOT  REMOVE  COVERS.  REFER  SERVICING  TO
FOR  CONTINUED  FIRE  PROTECTION.  REPLACE
CONNECTED  TO  GROUND.
QUALIFIED  PERSONNEL.
WARNING
AC
LINE VOLTAGE
100V
230V
220V
120V
SELECTION
207~250V
RANGE
90~110V
198~242V
108~132V
(50/60Hz)
250V
250V
T 10A
FUSE
T 6.3A
MAX.
1000VA
GND
ENSURE THE POWER IS REMOVED FROM
THE INSTRUMENT BEFORE REPLACING THE FUSE
POWER
SIGNAL  I / O
RS232
GPIB
GB Rx
SENSE  H
SOURCE  H
SENSE  L
SOURCE  L
RETURN
HI-POT
IR
HIGH  VOLTAGE
CAUTION
MAX.
6.0 kVDC
5.0 kVAC
SER. NO.  LB
High voltage terminal
Signal I/O, RS232
& USB port
Fan vents
Fuse selector
Line voltage
Optional GPIB port
GND
Return, Sense
and Source
terminals
SIGNAL I/O port
SIGNAL  I / O
The SIGNAL I/O port is used to
monitor the tester status (PASS,
FAIL, TEST) and input (START/
STOP signals). It is also used with
the Interlock key.
USB A port
Used for remote control.
RS232 interface
port
RS232
Used for remote control and
firmware updates.
Fan/Fan Vents
Exhaust fan. Allow enough room
for the fan to vent. Do not block the
fan openings.
GND
GND
Connect the GND (ground)
terminal to the earth ground.

---

## Page 21

GETTING STARTED
21
Line voltage input
220
230
100
120
Line voltage input:
100/120/220/230VAC ±10%
Line voltage fuse
220
230
100
120
Line voltage selector and fuse:
GPT-98XX:
100V/120V
T5A 250V
220V/230V
T2.5A 250V
GPT-99XX/99XXA:
100V/120V
T10A 250V
220V/230V
T6.3A 250V
Optional GPIB
port
GPIB
Optional GPIB interface for remote
control.
HIGH VOLTAGE
output terminal
GPT-99XX /99XXA
CAUTION
HIGH  VOLTAGE
MAX.
5.0 kVAC
6.0 kVDC
The HIGH VOLTAGE
terminal output is used for
outputting the testing
voltage.
WARNING
USE EXTREME CAUTION.
Do not touch the HIGH VOLTAGE terminal
during testing.
RETURN terminal GPT-9901A/9902A/
9903/9903A
RETURN
The RETURN terminal is
used for IR, DCW and ACW
tests.

---

## Page 22

GPT-9000/9000A Series User Manual
22
RETURN/
SENSE and
SOURCE
terminals
GPT-9904
GB Rx
SENSE  H
SOURCE  H
SENSE  L
SOURCE  L
RETURN
HI-POT
IR
The RETURN terminal is
used for IR, DCW and ACW
tests.
The SOURCE L/H and
SENSE L/H terminals are for
GB tests only.

---

## Page 23

GETTING STARTED
23
Set Up
Line Voltage Connection and Power Up
Background
Before powering up the GPT-9000/9900A
ensure the correct voltage has been selected on
the rear panel. The GPT-9000/9000A supports
line voltages of 100V/120V/220V and 230V.
Steps
1. Check the line voltage and the fuse
in the fuse holder.
Page 164
The desired line voltage
should line up with the
arrow on the fuse holder.
220
100
120
230
2. Connect the power cord to
the AC voltage input.
220
100
120
230
3. If the power cord does not
have an earth ground,
ensure the ground
terminal is connected to an
earth ground.
GND
Warning
Ensure the power cord is connected to an earth
ground. Failure could be harmful to the operator
and instrument.
4. Press the Power button.
POWER

---

## Page 24

GPT-9000/9000A Series User Manual
24
5. When the unit is powering up, all the LED
indicators will light. Check to make sure all 5
LED indicators are working.
6. Check to make sure the System Self Test passes
without errors.
S y s
e m
t
H a r
w a r
d
e
C
h
C h e c
i
g . .
n
.
F i r
w a r
m
e
C
h
S
Y
S
T E
S
M
E L F  T E
S T
k
e c
i
g . .
n
.
k
e c
i
g . .
n
.
k
After the System Self Test completes, the tester will
go into VIEW status and be ready to operate.
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
VIEW status
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
m A
WARNING
See the Appendix on page 1 for details if a self-test
error is detected.

---

## Page 25

GETTING STARTED
25
Installing the Optional GPIB Card
Background
The optional GPIB is a user-installable option.
Follow the instructions below to install the
GPIB card.
WARNING
Before installing the optional GPIB card ensure the
GPT-9000/9000A is turned off and disconnected
from power.
Steps
1. Remove the screws from the rear panel cover
plate.
2. Insert the GPIB card into the two slots on either
side of the opening. Push the card gently until it
is fully inserted.

---

## Page 26

GPT-9000/9000A Series User Manual
26
Workplace Precautions
Background
The GPT-9000/9900A is a high voltage
instrument that outputs dangerous voltages.
The following section describes precautions and
procedures that must be followed to ensure a
safe work environment.
WARNING
The GPT-9000/9000A generates voltages in excess
of 5kVAC or 6kVDC. Follow all safety precautions,
warnings and directions given in the following
section when using the instrument.
1. Only technically qualified personnel should be
allowed to operate the safety tester.
2. The operating workplace must be fully isolated,
especially when the instrument is in operation.
The instrument should be clearly labeled with
appropriate warning signage.
3. The operator should not wear any conductive
materials, jewelry, badges, or other items, such
wrist watches.
4. The operator should wear insulation gloves for
high voltage protection.
5. Ensure the earth ground of the line voltage is
properly grounded.
6. Ensure any devices that are adversely affected
by magnetic fields are not placed near the
tester.

---

## Page 27

GETTING STARTED
27
Operating Precautions
Background
The GPT-9000/9000A is a high voltage
instrument that outputs dangerous voltages.
The following section describes precautions and
procedures that must be followed to ensure that
the tester is operated in a safe manner.
WARNING
The GPT-9000/9000A generates voltages of up to
5kVAC or 6kVDC. Follow all safety precautions,
warnings and directions given in the following
section when using the instrument.
1. Never touch the safety tester, lead wires,
terminals, probes and other connected
equipment when the tester is testing.
2. Do not turn the safety tester on and off quickly
or repeatedly. When turning the power off,
please allow a few moments before turning the
power back on. This will allow the protection
circuits to properly initialize.
Do not turn the power off when a test is
running, unless in an emergency.
3. Only use those test leads supplied with the
instrument. Leads with inappropriate gauges
can be dangerous to both the operator and the
instrument.
For GB testing, never use the Sense leads on the
SOURCE terminals.
4. Do not short the HIGH VOLTAGE terminal
with ground. Doing so could charge the chassis
to dangerously high voltages.

---

## Page 28

GPT-9000/9000A Series User Manual
28
5. Ensure the earth ground of the line voltage is
properly grounded.
6. Only connect the test leads to the HIGH
VOLTAGE/SOURCE H/SENSE H terminals
before the start of a test. Keep the test leads
disconnected at all other times.
7. Always press the STOP button when pausing
testing.
8. Do not leave the safety tester unattended.
Always turn the power off when leaving the
testing area.
9. When remotely controlling the safety tester,
ensure adequate safety measures are in place to
prevent:
 Inadvertent output of the test voltage.
 Accidental contact with the instrument during
testing. Ensure that the instrument and DUT are
fully isolated when the instrument is remotely
controlled.
10. Ensure an adequate discharge time for the
DUT.
When DCW or IR tests are performed, the DUT,
test leads and probes become highly charged.
The GPT-9000/9000A has discharge circuitry to
discharge the DUT after each test. The time
required for a DUT to discharge depends on the
DUT and test voltage.
Never disconnect the safety tester before a
discharge is completed.

---

## Page 29

GETTING STARTED
29
Basic Safety Checks
Background
The GPT-9000/9000A is a high voltage device
and as such, daily safety checks should be
made to ensure safe operation.
1. Ensure all test leads are not broken and are free
from defects such as cracks or splitting.
2. Ensure the safety tester is always connected to
an earth ground.
3. Test the safety tester operation with a low
voltage/current output:
Ensure the safety tester generates a FAIL
judgment when the HIGH VOLTAGE and
RETURN terminals are shorted (using the
lowest voltage/current as the testing
parameters).
WARNING
Do not use high voltages/currents when the HIGH
VOLTAGE and RETURN terminals are shorted. It
may result in damage to the instrument.

---

## Page 30

GPT-9000/9000A Series User Manual
30
OPERATION
Menu Tree ....................................................................... 32
Menu Tree Overview ............................................................................... 33
Test Lead Connection ...................................................... 36
ACW, DCW, IR Connection .................................................................... 36
GB Connection .......................................................................................... 37
ACW, DCW, IR and GB Manual Testing ............................. 38
Choose/Recall a Manual Test Number ................................................. 39
Edit Manual Test Settings ....................................................................... 40
Setting the Test Function ......................................................................... 41
Setting the Test Voltage or Test Current ............................................... 42
Setting the Test Frequency ...................................................................... 43
Setting the Upper and Lower Limits ..................................................... 44
Setting a Reference Value ........................................................................ 46
Setting the Test Time (Timer) ................................................................. 47
Setting the Ramp Up Time ...................................................................... 50
Creating a MANU Test File Name ......................................................... 51
Setting the ARC Mode ............................................................................. 52
Setting PASS HOLD ................................................................................. 55
Setting FAIL MODE ................................................................................. 56
Setting MAX HOLD ................................................................................. 57
Setting the Grounding Mode .................................................................. 58
Saving and Exiting EDIT Status ............................................................. 63
Running a MANU Test ............................................................................ 64
PASS / FAIL MANU Test ....................................................................... 68
Zeroing of the Test Leads (GB only) ...................................................... 73
Special MANU Test Mode (000) ....................................... 76
Automatic Tests .............................................................. 81

---

## Page 31

OPERATION
31
Choose/Recall an Automatic Test ........................................................ 81
Edit Automatic Test Settings ................................................................. 83
Adding a Step to the Automatic Test ................................................... 84
Creating an AUTO Test File Name ....................................................... 85
Saving and Exiting EDIT Status ............................................................ 86
Automatic Test Page View ..................................................................... 87
Running an Automatic Test ................................................................... 90
Automatic Test Results ........................................................................... 94

---

## Page 32

GPT-9000/9000A Series User Manual
32
Menu Tree
This section describes the overall structure of the operation statuses
and modes for the GPT-9000/9000A safety testers. The testers have
two main testing modes (MANU, AUTO) and 5 main operation
statuses (VIEW, EDIT, READY, TEST and STOP).
status
S
E
T
T
status
O
T
S
P
status
Y
A
E
R
D
status
E
I
V
W
status
I
D
E
T
Press
START
Press
STOP
Press
MANU/
AUTO
Save the MANU
test or AUTO test
Press
STOP
Press
EDIT/
SAVE
Common Utility
Settings1
PAGE View
(AUTO mode
only)*
Press
PAGE
Press
ESC
Press
EDIT/
SAVE
Switch to AUTO
mode
MANU UTILITY
menu (MANU
mode only)1
Press
UTILITY
1 Press EDIT/SAVE to save settings, or ESC to cancel and return to the previous screen.
2 Press the STOP key twice for a FAIL result.
3 When in MANU mode, selecting MANU number 000 will enter the special manual mode.
4 The Sweep mode function is only accessible in the special manual mode.
PAGE View
(AUTO mode
only)*
PAGE View
(AUTO mode
only)1
Switch to MANU
mode
Special manual
mode
Press
UTILITY
Hold
MANU/
AUTO
MANU
no.
# 0003
status
S
A
P
S
status
I
A
F
L
PASS/FAIL
Judgement
Press
STOP
Press
STOP2
Press
START

---

## Page 33

OPERATION
33
Menu Tree Overview
VIEW status
VIEW status is used to view the parameters of
the selected manual test/automatic test. The
VIEW status is also used to put the tester into
MANU or AUTO mode.
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
A U T O = 0 0 1 - 0 0 2
W
VIEW status
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
M
A U
O
T
N A
_
m A
E
EDIT status
EDIT status is used to edit the manual test or
automatic test parameters. Pressing the
EDIT/SAVE key will save any changes.
Pressing the ESC key will cancel any changes.
I R
G B
A CW
D CW
I / L
H
O
I M E
T
R
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
2
M A N U = * * * - 0 0
EDIT status
m A
READY status
When the tester is in READY status, it is ready
to begin testing. Pressing the START button
will begin testing and put the tester into TEST
status. Pressing the MANU/AUTO key will
return the tester to VIEW status.
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
A
E
R
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
D
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
READY status
Y
m A

---

## Page 34

GPT-9000/9000A Series User Manual
34
TEST status
TEST status is active when a MANU test or
AUTO test is running. Pressing STOP will
cancel the MANU test or the remaining steps in
an AUTO test.
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
S
E
T
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
TEST status
T
m A
00 33
STOP status
STOP status is shown when a manual test or
automatic test did not finish running and has
been stopped by the operator. Pressing STOP
will return the tester to READY status.
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
O
T
S
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
STOP status
P
m A
00 33
Page View
Up to 16 tests can be used to create an
automatic test. Page View is used to see which
manual tests (steps) an automatic test is
composed of. The steps can be re-arranged and
deleted in Page View.
O V E
M
WA P
S
K I P
S
D E L
E
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 0 1
M A N U _ N
M E
A
V
A CW = 0 .
0 0 k
1
# 0 1 : 0 1 0
# 0 2 : 0 0 1
# 0 3 : 0 0 3
# 0 4 : 0 0 4
# 0 5 : 0 0 7
# 0 6 : 0 0 3
# 0 7 : 0 3 8
# 0 8 : 0 0 5
# 0 9 :
# 1 0 :
# 1 1 :
# 1 2 :
# 1 3 :
# 1 4 :
# 1 5 :
# 1 6 :
*
1 . 0 0 m A
H I
E
S
= 0
T
_

---

## Page 35

OPERATION
35
AUTO mode
AUTO indicates that the tester is in AUTO
mode. AUTO mode is for creating/running a
sequence of up to 16 MANU tests.
I R
G B
A CW
D CW
A D D
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
A U
O
T
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
2
A U T O = 0 0 3 - 0 0
AUTO mode
m A
MANU mode
MANU mode is used to create and/or execute a
single test. MANU indicates that the manual
test mode is active.
I R
G B
A CW
D CW
I / L
H
O
I M E
T
R
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
2
M A N U = * * * - 0 0
MANU mode
m A
Common Utility
Settings
This utility controls the LCD, buzzer, interface
and control settings. These settings are system
wide.
K e y  L o
k : O
c
F
F
S t a r t
t r l
C
D o u b l e
A c t
i
n
o
L C D
B U Z Z
N T E
I
R
C T R L
:
: F R O N T
P A N
M
O
C
MO
U
N
T I L I T Y
E L
F
O
F
I N T E R L
C K :
O
O
F
F
MANU Utility
Settings
The Manu Utility settings are configured for
each MANU test separately. The settings
include: ARC MODE, PASS HOLD, FAIL
MODE, MAX HOLD and GROUND MODE.
L I T Y
I
M A
U
N
U T
2
M A N U = * * * - 0 0
A R C   M
D E : O
O
F
F
G R O U N D  MO D E :
N
O
P A S S  H
L D :
O
O
F
F
F A I L  M
D E :
O
P
S T O
M A X   H O L D : O F F

---

## Page 36

GPT-9000/9000A Series User Manual
36
Test Lead Connection
This section describes how to connect the GPT-9000/GPT-9000A to
a DUT for withstanding, insulation resistance or ground bond
testing.
ACW, DCW, IR Connection
Background
ACW, DCW and IR tests use the HIGH
VOLTAGE terminal and RETURN terminal
with the GHT-114 test leads.
ACW, DCW, IR
Connection
High Voltage terminal
DUT
GPT-9000
Return terminal
Steps
1. Turn the power off on the safety tester.
2. Connect the high voltage test lead(red) to the
HIGH VOLTAGE terminal and screw firmly
into place.
3. Connect the return test lead(white) into the
RETURN terminal and screw the protector bar
into place, as shown below.
HIGH VOLTAGE
Terminal
RETURN
Terminal

---

## Page 37

OPERATION
37
GB Connection
Background
GB tests use the SENSE H/L and SOURCE H/L
terminals with the GTL-115 test leads.
GB Connection
Source H
DUT
GPT-9000
Sense L
Sense H
Source L
Steps
1. Turn the power off on the safety tester.
2. Connect the Sense H lead to the SENSE H
terminal.
3. Connect the Sense L lead to the SENSE L
terminal.
4. Connect the Source H lead to the SOURCE H
terminal.
5. Connect the Source L lead to the SOURCE L
terminal.
SOURCE  H
SENSE  H
SOURCE  L
SENSE  L
GB Rx
RETURN
HI-POT
IR
Sense H lead
Sense L lead
Source L lead
Source H lead

---

## Page 38

GPT-9000/9000A Series User Manual
38
ACW, DCW, IR and GB Manual Testing
This section describes how to create, edit and run a single ACW,
DCW, IR or GB safety test. Each Manual setting described in this
chapter only applies to the selected manual test – no other manual tests
are affected.
Each manual test can be stored/recalled to/from one of 100
memory locations. Each stored manual test can be used as a test
step when creating an AUTO test (page 81).
 Choose/Recall a Manual Test number → from page 39.
 Edit Manual Test Settings → from page 40.
 Setting the Test Function→ from page 41.
 Setting the Test Voltage or Test Current→ from page 42.
 Setting the Test Frequency → from page 43.
 Setting the Upper and Lower Limits → from page 44.
 Setting a Reference Value → from page 46.
 Setting the Test Time (Timer) → from page 47.
 Setting the Ramp Up Time → from page 50.
 Creating a MANU Test File Name→ from page 51.
 Setting the ARC Mode → from page 52.
 Setting PASS HOLD→ from page 55.
 Setting FAIL MODE→ from page 56.
 Setting MAX HOLD→ from page 57.
 Setting the Grounding Mode → from page 58.
 Saving and Exiting EDIT Status→ from page 63.
 Running a MANU Test → from page 64.
 PASS / FAIL MANU Test → from page 68.
 Zeroing of the Test Leads (GB only) → from page 73
 Special MANU Test Mode (000) → from page 76
Before operating the GPT-9000/9000A please read the safety
precautions as outlined in the Set Up chapter on page 23.

---

## Page 39

OPERATION
39
Choose/Recall a Manual Test Number
Background
ACW, DCW, IR and GB tests can only be
created in the MANU (manual) mode. MANU
number 001 to 100 can be saved and thus be
loaded when editing/creating a MANU test or
AUTO test. MANU number 000 is a special
mode. See page 73 for details on the special
mode.
Steps
1. If the tester is in AUTO mode,
press and hold the MANU/AUTO
key for three seconds to switch to
MANU mode.
The tester can only switch between
AUTO and MANU mode when in
the VIEW status.
MANU/AUTO
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
A U T O = 0 0 1 - 0 0 2
W
VIEW status
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
M
A U
O
T
N A
_
m A
E
2. Use the scroll wheel to choose the
MANU number.
MANU #
001~100
(MANU# 000 is a special mode)
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
2
M A N U = * * * - 0 0
MANU number
m A

---

## Page 40

GPT-9000/9000A Series User Manual
40
Note
The MANU number can only be chosen in VIEW
status. If in the EDIT status, switch to the VIEW
status by pressing the EDIT/SAVE or ESC key.
Edit Manual Test Settings
Background
To edit any of the manual test settings, the
tester must be in EDIT status.
Any settings or parameters that are edited only
apply to the currently selected MANU number.
Steps
1. Press the EDIT/SAVE key when in
VIEW status to enter the EDIT
status. This will enter the EDIT
status for the chosen test number.
EDIT/SAVE
I R
G B
A CW
D CW
I / L
H
O
I M E
T
R
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
2
M A N U = * * * - 0 0
E
I
V
W
m A
2. The Status changes from VIEW to EDIT.
Note
Pressing the EDIT/SAVE key again will save the
settings for the current test and return back to
VIEW status.

---

## Page 41

OPERATION
41
Setting the Test Function
Background
After a MANU number has been chosen and
the tester is in EDIT status, a test function can
be set.
There are four test functions, AC Withstand,
DC Withstand, Insulation Resistance and
Ground Bond.
Steps
1. To choose the test function, press the ACW,
DCW, IR or GB soft-keys.
A CW
D CW
I R
G B
2. The test function soft-key is highlighted.
I R
G B
A CW
D CW
I / L
H
O
I M E
T
R
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
2
M A N U = * * * - 0 0
test function
m A
Note
The chosen test function only applies to the
current test.

---

## Page 42

GPT-9000/9000A Series User Manual
42
Setting the Test Voltage or Test Current
Background
The test voltage can be set from 0.050kV to 5kV
for ACW, 0.050kV to 6kV for DCW and 0.050 to
1kV for IR (50V steps*). For GB tests the test
current can be set from 3A to 30A (GPT-98XX)
or 3A to 32A (GPT-99XX).
* GPT-99XX/GPT-99XXA includes a 125V test
point.
Steps
1. Press the UP / DOWN arrow keys
to bring the cursor to the voltage
setting.
I R
G B
A CW
D CW
I / L
H
O
I M E
T
R
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
2
M A N U = * * * - 0 0
cursor
m A
2. Use the scroll wheel to set the
voltage level.
ACW
DCW
IR
GB
0.050kV ~ 5kV 1
0.050kV ~ 6kV 2
0.05kV ~ 1kV (50V steps) 3
3.00A ~ 33.00A (GPT-98XX)
3.00A~ 33.00A (GPT-99XX)
1 At least 0.5 seconds is needed to reach a set
voltage of 50V/10mA.
2 At least 0.5 seconds is needed to reach a set
voltage of 50V/2mA.
3 GPT-99XX/99XXA includes a 125V test point.

---

## Page 43

OPERATION
43
Note
When setting the voltage, be aware that a
maximum of 200VA can be set for ACW and 50W
for DCW (GPT-98XX) or 500VA and 100W,
respectively for GPT-99XX/99XXA.
The ground bond voltage (GBV) is calculated as
the HI SET limit x Test Current.
Setting the Test Frequency
Background
A test frequency of 60Hz or 50Hz can be set,
regardless of the input line voltage.  The test
frequency setting only applies to ACW and GB
tests.
Steps
1. Press the UP / DOWN arrow keys
to bring the cursor to the FREQ
setting.
I R
G B
m A
A CW
D CW
I / L
H
O
I M E
T
R
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
2
M A N U = * * * - 0 0
cursor
2. Use the scroll wheel to set the test
frequency.
ACW, GB
50Hz, 60Hz
Note
The test frequency can only be set for ACW or GB
tests.

---

## Page 44

GPT-9000/9000A Series User Manual
44
Setting the Upper and Lower Limits
Background
There is both a LO and HI judgment setting.
When the measured value is below the LO SET
setting, the test will be judged as FAIL. When
the value exceeds the HI SET setting the test
will be judged as FAIL. Any measurement
between the LO SET and HI SET setting is
judged as PASS. The LO SET limit cannot be
made greater than the HI SET limit.
Steps
1. Press the HI/LO soft-key or use
the UP / DOWN arrow keys to
bring the cursor to the HI SET
(ACW/DCW/GB) setting or the
LO SET(IR) setting.
I / L
H
O
OR
I R
G B
A CW
D CW
I / L
H
O
I M E
T
R
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
2
M A N U = * * * - 0 0
cursor
m A
2. Use the scroll wheel to set the HI
SET/LO SET limit*.
ACW (HI)
DCW (HI)
IR (LO)
GB (HI)
0.001mA~042.0mA (GPT-98XX)
0.001mA~110.0mA (GPT-99XX/
99XXA)
0.001mA~011.0mA (GPT-98XX)
0.001mA~021.0mA (GPT-99XX/
99XXA)
0001MΩ ~ 9999MΩ (GPT-98XX)
0.001GΩ ~ 50.00GΩ (GPT-99XX/
99XXA)
000.1mΩ ~ 650.0mΩ

---

## Page 45

OPERATION
45
3. Press the HI/LO soft-key again or
press the DOWN arrow key to
switch between HI SET and LO
SET.
I / L
H
O
OR
I R
G B
A CW
D CW
I / L
H
O
I M E
T
R
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
0
L
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
2
M A N U = * * * - 0 0
cursor
1 . 0 0 m A
I
H
E
S
= 0
T
m A
4. Use the scroll wheel to set the HI
SET/LO SET limit*.
ACW (LO)
DCW (LO)
IR (HI)
GB (LO)
0.000mA~041.9mA (GPT-98XX)
0.000mA~109.9mA (GPT-99XX/
99XXA)
0.000mA~010.9mA (GPT-98XX)
0.000mA~020.9mA (GPT-99XX/
99XXA)
0001MΩ~9999MΩ, ∞ (GPT-98XX)
0.001GΩ~50.00GΩ, ∞ (GPT-99XX/
99XXA)
000.0mΩ ~ 649.9mΩ
Note
* Please note that the resolution of the measured
value depends on the resolution of HI SET setting.
Note
The LO SET setting is limited by the HI SET
setting. The LO SET limit cannot be greater than
the HI SET limit.
When setting the current, be aware that a
maximum of 200VA can be set for ACW and 50W
for DCW (GPT-98XX) or 500VA and 100W,
respectively for GPT-99XX/99XXA.

---

## Page 46

GPT-9000/9000A Series User Manual
46
Setting a Reference Value
Background
The REF# acts as an offset. The REF# value is
subtracted from the measured current (ACW,
DCW) or measured resistance (IR, GB).
Steps
1. Press the UP / DOWN arrow keys
to bring the cursor to the
REF# setting.
I R
G B
m A
A CW
D CW
I / L
H
O
I M E
T
R
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
0
L
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
2
M A N U = * * * - 0 0
cursor
2. Use the scroll wheel to set the
REF# value.
ACW
DCW
IR
GB
0.000mA~HI SET current-0.1mA
0.000mA~HI SET current-0.1mA
0000MΩ~HI SETΩ-1MΩ
000.0mΩ~HI SETΩ-0.1mΩ
Note
For GB tests, a reference offset can be
automatically created using the zeroing function.
See page 73 for details.

---

## Page 47

OPERATION
47
Setting the Test Time (Timer)
Background
The TIMER setting is used to set the test time
for the current test. The test time determines
how long the test voltage or current is applied
to the DUT. This test time does not include
Ramp
, initial start time or discharge time
(note: GB does not have Ramp
or discharge
times). The test time can be set from 0.5 seconds
to 999.9 seconds for ACW, DCW and GB and
1.0 second to 999.9 seconds for IR, with a
resolution of 0.1 seconds for all modes.  The
timer can be turned off when in the special
MANU test mode when using the ACW or
DCW test functions.
Each test has an initial test time of
approximately 150ms and a discharge time
(except GB). The total discharge time depends
on the DUT and test voltage.
Discharge time
Test V
time
Start V
Initial time
TEST TIME
RAMP
(Approximately 150ms)
Steps
1. Press the TIMER soft-key or use
the UP/DOWN arrow keys to
bring the cursor to the TIMER
setting.
I M E
T
R
OR

---

## Page 48

GPT-9000/9000A Series User Manual
48
I R
G B
m A
A CW
D CW
I / L
H
O
I M E
T
R
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
0
L
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
2
M A N U = * * * - 0 0
cursor
2. Use the scroll wheel to set the
TIMER value.
ACW
DCW
IR
GB
000.5s~999.9s
000.5s~999.9s
001.0s~999.9s
000.5s~999.9s
Note
With the ACW test function, when the test current
is between 30mA and 40mA (GPT-98XX) or 80mA
and 100mA (GPT-99XX/99XXA), the ramp time +
test time cannot exceed 240 seconds. At this
current level, the tester also needs to pause after a
test for a time equal to or greater than the output
time. See the specifications on page 167 for
details.
Special Manual
Mode
When in special MANU test mode (page 73) the
Timer can be turned off when using the DCW
or ACW test function.
Hold the TIMER soft-key for 3
seconds to turn the timer off.
I M E
T
R

---

## Page 49

OPERATION
49
Note
The timer can only be turned off under special
MANU test mode, however there is a limitation:
The timer cannot be turned off (limited to 240s) if
the test current is between 30mA and 40mA (GPT-
98XX) or 80mA and 100mA (GPT-99XX/99XXA) in
ACW mode.
The discharge time and initial test time cannot be
edited.

---

## Page 50

GPT-9000/9000A Series User Manual
50
Setting the Ramp Up Time
Background
The Ramp Up time is the total time taken for
the tester to reach the test voltage level. The
Ramp Up time starts after the initial time
(approximately 150ms) with a start voltage of
50 volts. The Ramp Up time can be set from
000.1 to 999.9 seconds. The Ramp Up time is
only applicable for ACW, DCW and IR tests.
Discharge time
Test V
time
Start V
Initial time
TEST TIME
RAMP
(Approximately 150ms)
Steps
1. Use the UP/DOWN arrow keys to
bring the cursor to the RAMP
setting.
I R
G B
m A
A CW
D CW
I / L
H
O
I M E
T
R
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
0
L
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
2
M A N U = * * * - 0 0
cursor
2. Use the scroll wheel to set the
RAMP
value.
ACW
DCW
IR
000.1s~999.9s
000.1s~999.9s
000.1s~999.9s
Note
The discharge time and initial test time cannot be
edited.

---

## Page 51

OPERATION
51
Creating a MANU Test File Name
Background
Each manual test can have a user-defined test
file name (default: MANU_NAME) up to 10
characters long. See the character list below for
the allowed characters.
Character List
0 1 2 3 4 5 6 7 8 9
WX Y Z
M
V
O P
R
Q
T U
S
N
L
A B C D E F G H I J K
w x y z
m
v
o p
r
q
t u
s
n
l
a b c d e f g h i j k
+ - * / _ = : Ω? ( ) < > [ ]
Steps
1. Use the UP/DOWN arrow keys to
bring the cursor to the MANU test
file name at the top of the screen.
The test file name is initially set as
MANU_NAME.
I R
G B
m A
A CW
D CW
I / L
H
O
I M E
T
R
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
0
L
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
2
M A N U = * * * - 0 0
cursor
2. Use the scroll wheel to scroll
through the available characters.
3. Press the Left/Right arrow keys to
go the next character.
4. The MANU test file name is set when the
current test setting is saved or when the cursor
is moved to another setting.

---

## Page 52

GPT-9000/9000A Series User Manual
52
Setting the ARC Mode
Background
ARC detection, otherwise known as flashover
detection, detects fast voltage or current
transients that are not normally detected. Arcing
is usually an indicator of poor withstanding
insulation, electrode gaps or other insulating
problems that cause temporary spikes in current
or voltage during ACW and DCW testing.
There are three ARC detection settings: OFF,
ON AND CONTINUE, ON AND STOP.
The ON AND CONTINUE setting will detect
arcs over the ARC current level and continue
the test, the ON AND STOP setting will stop the
test when an arc is detected.
ARC mode settings only apply to ACW and
DCW tests.
Steps
1. Press the UTILITY key on the front
panel when the tester is in EDIT
status. The tester will go to the
MANU Utility for the current test.
UTILITY
L I T Y
I
M A
U
N
U T
2
M A N U = * * * - 0 0
A R C   M
D E : O
O
F
F
G R O U N D  MO D E :
N
O
P A S S  H
L D :
O
O
F
F
F A I L  M
D E :
O
P
S T O
M A X   H O L D : O F F
Note
The MANU UTILITY settings only apply to the
selected MANU test.
2. Use the UP/DOWN arrow keys to
move to the ARC MODE setting.

---

## Page 53

OPERATION
53
3. Use the scroll wheel to set the ARC
mode.
ARC MODES: OFF, ON AND CONTINUE,
ON AND STOP
4. Press the EDIT/SAVE key to save
and exit the MANU Utility and go
back to EDIT status.
EDIT/SAVE
I R
G B
m A
A CW
D CW
I / L
H
O
I M E
T
R
E
F R E Q =
0 H z
6
0
100k
V
0 0 m A
R
A
C
=
1 .
0
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
2
M A N U = * * * - 0 0
Note
The ESC key can be pressed at any time in the
Utility menu to cancel and exit.
5. If the ARC MODE was set to either ON AND
CONTINUE, or ON AND STOP, the ARC
current level can be edited.
6. Use the UP/DOWN arrow keys to
move the cursor to the ARC setting.
7. Use the scroll wheel to edit the
ARC level.
GPT-98XX:
ACW
DCW
1.000mA~080.0mA
1.000mA~020.0mA
GPT-99XX/99XXA:
ACW
DCW
2.000mA~200.0mA
2.000mA~040.0mA

---

## Page 54

GPT-9000/9000A Series User Manual
54
Note
The ARC setting range is directly related to the HI
SET current limit.
ACW: GPT-98XX
HI SET Limit
ARC Range
0.001mA~0.999mA
1.000mA ~2.000mA
01.00mA~09.99mA
01.00mA ~20.00mA
010.0mA~042.0mA
001.0mA ~080.0mA
ACW: GPT-99XX/99XXA
HI SET Limit
ARC Range
0.001mA~1.100mA
2.000mA
01.11mA~11.00mA
02.00mA ~20.00mA
011.1mA~110.0mA
002.0mA ~200.0mA
DCW: GPT-98XX
HI SET Limit
ARC Range
0.001mA~0.999mA
1.000mA ~2.000mA
01.00mA~09.99mA
01.00mA ~20.00mA
010.0mA~011.0mA
001.0mA ~020.0mA
DCW: GPT-99XX/99XXA
HI SET Limit
ARC Range
0.001mA~1.100mA
2.000mA
01.11mA~11.00mA
02.00mA ~20.00mA
011.1mA~021.0mA
002.0mA ~040.0mA

---

## Page 55

OPERATION
55
Setting PASS HOLD
Background
The PASS HOLD settings only apply to the
selected test in an AUTO test. When the PASS
HOLD setting is set to ON, a PASS judgment is
held until the START button is pressed.
Note
The PASS HOLD setting only applies to AUTO
tests. This setting is ignored when running a
single  MANU test.
Steps
1. Press the UTILITY key on the front
panel when the tester is in EDIT
status. The display will go from the
normal EDIT status to the MANU
Utility menu for the current test.
UTILITY
L I T Y
I
M A
U
N
U T
2
M A N U = * * * - 0 0
A R C   M
D E : O
O
F
F
G R O U N D  MO D E :
N
O
P A S S  H
L D :
O
O
F
F
F A I L  M
D E :
O
P
S T O
M A X   H O L D : O F F
Note
The MANU UTILITY settings only apply to the
selected MANU test.
2. Use the UP/DOWN arrow keys to
move to the PASS HOLD setting.
3. Use the scroll wheel to set PASS
HOLD.
PASS HOLD OFF, ON
4. Press the EDIT/SAVE key to save
and exit the MANU Utility menu.
EDIT/SAVE

---

## Page 56

GPT-9000/9000A Series User Manual
56
Note
The ESC key can be pressed at any time in the
MANU Utility menu to cancel and exit.
Setting FAIL MODE
Background
The FAIL MODE settings only apply to the
selected test in AUTO tests.
FAIL MODE has three options, CONTINUE,
HOLD and STOP.
When FAIL MODE is set to CONTINUE the
tester will continue testing after a FAIL
judgment.
When set to HOLD, the tester will hold the test
on a FAIL judgment, and then continue testing
after the START key is pressed.
The STOP mode will completely stop the test
after a FAIL judgment.
Note
The FAIL MODE setting only applies to AUTO
tests. This setting is ignored when running
MANU tests.
Steps
1. Press the UTILITY key on the front
panel when the tester is in
MANU/EDIT status. The display
will go from the normal EDIT
status to the MANU Utility menu
for the current test.
UTILITY
L I T Y
I
M A
U
N
U T
2
M A N U = * * * - 0 0
A R C   M
D E : O
O
F
F
G R O U N D  MO D E :
N
O
P A S S  H
L D :
O
O
F
F
F A I L  M
D E :
O
P
S T O
M A X   H O L D : O F F

---

## Page 57

OPERATION
57
2. Use the UP/DOWN arrow keys to
move to the FAIL MODE setting.
3. Use the scroll wheel to set FAIL
MODE.
FAIL MODE CONTINUE, HOLD, STOP
4. Press the EDIT/SAVE key to save
and exit the MANU Utility menu.
EDIT/SAVE
Note
The ESC key can be pressed at any time in the
MANU Utility menu to cancel and exit.
Setting MAX HOLD
Background
The MAX HOLD setting will hold the
maximum current measured in the ACW and
DCW tests or the maximum resistance
measured in IR and GB tests.
Steps
1. Press the UTILITY key on the front
panel when the tester is in EDIT
status. The display will go from the
normal EDIT status to the MANU
Utility menu for the current test.
UTILITY
L I T Y
I
M A
U
N
U T
2
M A N U = * * * - 0 0
A R C   M
D E : O
O
F
F
G R O U N D  MO
P A S S  H
L D :
O
O
F
F
F A I L  M
D E :
O
P
S T O
M A X   H O L D : O F F
D E :
N
O
Note
The MANU UTILITY settings only apply to the
selected MANU test.

---

## Page 58

GPT-9000/9000A Series User Manual
58
2. Use the UP/DOWN arrow keys to
move to the MAX HOLD setting.
3. Use the scroll wheel to set MAX
HOLD.
MAX HOLD OFF, ON
4. Press the EDIT/SAVE key to save
and exit the MANU Utility menu.
EDIT/SAVE
Note
The ESC key can be pressed at any time in the
MANU Utility menu to cancel and exit.
Setting the Grounding Mode
Background
When GROUND MODE is set to ON, the GPT-
9000/9000A grounds the return terminal to the
ground. This mode is best for DUTs that are
grounded to an earth ground by their chassis,
fixtures or operation environment. This mode
measures the potential of the HIGH VOLTAGE
terminal with respect to earth ground. This
means that any stray capacitance/resistance
that leaks to earth ground will also be
measured. This is the safest testing mode,
though potentially not as accurate.
When GROUND MODE is set to OFF, the
return terminal is floating with respect to the
earth ground. This mode is for DUTs that are
floating and not directly connected to an earth
ground. This is more accurate than when
GROUND MODE is set to ON as any stray
capacitance/resistance that leaks to the earth

---

## Page 59

OPERATION
59
ground from the DUT side of the testing circuit
will not be measured. For this reason, this
testing mode is able to measure to a higher
resolution.
The GROUND MODE is always set to OFF for
IR and GB tests.
GROUND MODE = ON, DUT grounded
High Voltage terminal
Return terminal
DUT
GPT-9000/9000A
stray
resistance,
capacitance
GROUND MODE = ON, DUT floating
High Voltage terminal
DUT
GPT-9000/9000A
stray
resistance,
capacitance
Return terminal

---

## Page 60

GPT-9000/9000A Series User Manual
60
GROUND MODE = OFF, DUT floating
High Voltage terminal
DUT
GPT-9000/9000A
stray
resistance,
capacitance
Return terminal
GPT-9804/9904 (GB testing)
DUT
Source H
Source L
Sense H
Sense L
stray
resistance,
capacitance
GROUND MODE = OFF, DUT grounded
High Voltage terminal
DUT
GPT-9000/9000A
stray
resistance,
capacitance
Return terminal
GPT-9804/9904 (GB testing)
DUT
Source H
Source L
Sense H
Sense L
stray
resistance,
capacitance

---

## Page 61

OPERATION
61
Warning
When GROUND MODE is set to OFF, the DUT,
fixtures or connected instrumentation cannot be
grounded. This will short circuit the internal
circuitry during a test.
For ACW and DCW tests, if it is not known whether
the DUT test setup is grounded or not, always set
GROUND MODE to ON.
Only set GROUND MODE to OFF when the DUT
is floating electrically.
Steps
1. Press the UTILITY key on the front
panel when the tester is in EDIT
status. The display will go from the
normal EDIT status to the MANU
Utility menu for the current test.
UTILITY
L I T Y
I
M A
U
N
U T
2
M A N U = * * * - 0 0
A R C   M
D E : O
O
F
F
G R O U N D  MO D E :
P A S S  H
L D :
O
O
F
F
F A I L  M
D E :
O
P
S T O
M A X   H O L D : O F F
N
O
Note
The MANU UTILITY settings only apply to the
selected MANU test.
2. Use the UP/DOWN arrow keys to
move the cursor to the GROUND
MODE setting.
3. Use the scroll wheel to set the
GROUND MODE.
GROUND MODE OFF, ON
4. Press the EDIT/SAVE key to save
and exit the MANU Utility menu.
EDIT/SAVE

---

## Page 62

GPT-9000/9000A Series User Manual
62
5. The GROUND MODE icon on the display
changes accordingly.
G B
I / L
H
E
D
E
M
T I
E R
E
R
F
=
#
M
N A
_
1 . 0 0 m A
= 0
0 0 . 1 S
0
=
GROUND
MODE = OFF
m A
G B
I / L
H
E
D
E
M
T I
E R
E
R
F
=
#
M
N A
_
1 . 0 0 m A
= 0
0 0 . 1 S
0
=
GROUND
MODE = ON
m A
Note
The ESC key can be pressed at any time in the
MANU Utility menu to cancel and exit.
IR and GB tests can only have GROUND MODE
set to OFF.

---

## Page 63

OPERATION
63
Saving and Exiting EDIT Status
Background
After all test parameters have been set, the test
can be saved. After a test is saved it can be used
when creating an AUTO test.
Warning
The special MANU number, 000, can be saved,
however it cannot be used for AUTO tests. See
page 73 for details.
Steps
1. When in EDIT status, press the
EDIT/SAVE key to save the
current test. This will enter the
VIEW status for the chosen test
number.
EDIT/SAVE
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
2
M A N U = * * * - 0 0
I
D
E
T
m A
2. The Status changes from EDIT to VIEW.
Note
Pressing the EDIT/SAVE key again will return the
tester back to EDIT status for the current test.

---

## Page 64

GPT-9000/9000A Series User Manual
64
Running a MANU Test
Background
A test can be run when the tester is in READY
status.
Note
The tester cannot start to run a test under the
following conditions:
 A protection setting has been tripped; when a
protection setting has been tripped the
corresponding error message is displayed on
the screen. See page 165 for a comprehensive
list of the all the setting errors.
 The INTERLOCK function is ON and the
Interlock key is not inserted in the signal I/O
port (page 102).
 The STOP signal has been received remotely.
If Double Action is ON, ensure the START
button is pressed immediately after the STOP
button (<0.5s).
Note
When a test is running the voltage output
cannot be changed, unless the test is under the
special manual mode. See page 73 for details.
Steps
1. Ensure the tester is in VIEW status
for the current test. Save the
current test if necessary.
Page 63
I R
G B
m A
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
VIEW status
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0

---

## Page 65

OPERATION
65
2. Press the STOP button to put the
tester into the READY status.
STOP
I R
G B
m A
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
A
E
R
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
D
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
READY status
Y
3. The READY indicator will be lit
blue when in the READY status.
READY
4. Press the START button when the
tester is in the READY status. The
manual test starts automatically
and the tester goes into the TEST
status.
START
5. The TEST indicator will be lit
orange when in the TEST status.
TEST
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
S
E
T
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
TEST status
T
m A
00 00
6. The test will start by showing the remaining
ramp up time, followed by the remaining test
time. The test will continue until the test is
finished or the test is stopped.

---

## Page 66

GPT-9000/9000A Series User Manual
66
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
S
E
T
M
T I
E
= 0 0 3 . 2 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
T
remaining TIMER time
00 37m
A
remaining RAMP    time
ACW Example
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
S
E
T
M
T I
E
= 0 0 3 . 2 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
T
Test Voltage
Measured Current
00 37m
A
DCW Example
I R
G B
A CW
D CW
E
0
100k
V
S
E
T
M
T I
E
= 0 0 3 . 2 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
T
Test Voltage
Measured Current
00 56m
A
IR Example
I R
G B
A CW
D CW
E
0
050k
V
S
E
T
M
T I
E
= 0 0 3 . 2 S
R
0 0 MΩ
E
R
F
=
#
0 0
1 1 0 0 MΩ
I
H
E
S
=
T
0 0 . 1 S
0
A M P
=
R
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
T
Test Voltage
Measured Resistance
1056
MΩ
GB Example
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
3 01A
S
E
T
G B V = 0 . 6 2 2 V
M
T I
E
= 0 0 3 . 2 S
R
. 0 mΩ
E
R
F
=
#
0 0
0
0 0 . 0 mΩ
I
H
E
S
= 3
T
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
T
Test Current
Measured Resistance
200 7mΩ

---

## Page 67

OPERATION
67
Stop the Test
1. To stop the test at any time when it
is running, press the STOP button.
The test will stop immediately.
When the STOP button is pressed,
a judgment is not made on the test.
All panel keys except the STOP
button are locked when the tester
is in STOP status.
STOP
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
O
T
S
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
STOP status
P
m A
00 00
2. To put the tester back into READY
status, press the STOP button
again.
STOP
Exit TEST Status
To exit testing, press the
MANU/AUTO key when the
tester is in the READY status. The
tester will revert to the VIEW
status for the current test.
MANU/AUTO
I R
G B
m A
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
Note
Do not touch any terminals, test leads or any other
connections when the test is on.

---

## Page 68

GPT-9000/9000A Series User Manual
68
PASS / FAIL MANU Test
Background
If the test is allowed to run to completion (the
test is not stopped or a protection setting is not
tripped) then the tester will judge the test as
either PASS or FAIL.
Note
The test will be judged PASS when:
 The HI SET and LO SET limits have not been
tripped during the test time.
The test will be judged FAIL when:
 Either the HI SET or LO SET limit has been
tripped during the test time.
 A protection setting has been tripped during
the test time. See page 165 for a list of error
messages.
PASS Judgment
1. When the test is judged as PASS,
PASS will be displayed, the buzzer
will sound and the PASS indicator
will be lit green.
PASS
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
S
A
P
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
S
m A
00 37
2. The PASS judgment will be held on the display
until the STOP or START button is pressed.
Pressing the STOP button will
return the tester to the READY
status.
STOP

---

## Page 69

OPERATION
69
Pressing the START button will
restart the test.
START
Note
The buzzer will only sound if the Pass Sound is set
to ON. See page 99 for details.
The START button is disabled when the buzzer is
beeping.
PASS Timing
Diagrams
The timing diagrams below show the ACW, DCW,
IR and GB timing for the START status, TEST
status and PASS judgment.
ACW PASS
Timing
Discharge time
Output V
time
Initial time
START
TEST
PASS
RAMP
TEST TIME
(Approximately 150ms)
DCW PASS
Timing
Discharge time
Output V
time
Initial time
START
TEST
PASS
RAMP
TEST TIME
(Approximately 150ms)

---

## Page 70

GPT-9000/9000A Series User Manual
70
IR PASS Timing
Discharge time
Output V
time
Initial time
START
TEST
PASS
RAMP
TEST TIME
(Approximately 150ms)
GB PASS Timing
Output I
time
START
TEST
PASS
0.5s
Initial time
Total Test Time
(Approximately 150ms)
FAIL Judgment
1. When the test is judged as FAIL,
FAIL will be displayed, the buzzer
will sound and the FAIL indicator
will be lit red.
As soon as a test is judged FAIL,
power is cut from the terminals.
FAIL
I R
G B
A CW
D CW
F R E Q =
0 H z
6
0
100k
V
I
A
F
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
2
M A
U
N
0 0
_
2
M A N U = * * * - 0 0
L
m A
01 37
2. The FAIL judgment will be held on
the display until the STOP button
is pressed. Pressing the STOP
button twice will return the tester
to the READY status.
STOP

---

## Page 71

OPERATION
71
3. The READY indicator will be lit
blue in the READY status.
READY
I R
G B
m A
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
A
E
R
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
D
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
READY status
Y
Note
The buzzer will only sound if Fail Sound is set to
ON. See page 99 for details.
FAIL Timing
Diagrams
The timing diagrams below show the ACW, DCW,
IR and GB timing for the START status, TEST
status and FAIL judgment.
ACW FAIL Timing
START
TEST
FAIL
Discharge time
Output V
time
Initial time
RAMP
TEST TIME
(Approximately 150ms)
DCW FAIL Timing
FAIL
Discharge time
Output V
time
Initial time
RAMP
START
TEST
TEST TIME
(Approximately 150ms)

---

## Page 72

GPT-9000/9000A Series User Manual
72
IR FAIL Timing
START
TEST
FAIL
Discharge time
Output V
time
Initial time
RAMP
TEST TIME
(Approximately 150ms)
GB FAIL Timing
Output I
time
START
TEST
FAIL
0.5s
Initial time
Total Test Time
(Approximately 150ms)

---

## Page 73

OPERATION
73
Zeroing of the Test Leads (GB only)
Background
The Zeroing function is used to determine the
resistance of the test leads for GB tests. When a
zero check is performed, the reference is
automatically set to the measured resistance of
the test leads.
This function is only available for GB testing.
Steps
1. Ensure the tester is in VIEW status
for the current GB test. Save the
current test if necessary.
Page 63
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
E
I
V
G B V =      V
M
T I
E
= 0 0 3 . 2 S
R
. 0 mΩ
E
R
F
=
#
0 0
0
0 0 . 0 mΩ
I
H
E
S
= 3
T
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
W
mΩ
0
3 01A
2. Short the positive and negative alligator clips as
shown below.
3. Press the STOP button to put the
tester into the READY status.
STOP

---

## Page 74

GPT-9000/9000A Series User Manual
74
4. The ZERO function can be
activated by pressing the
corresponding soft-key in the
READY status. The ZERO soft-key
will be highlighted.
E R O
Z
5. Press the START button to perform
the zero check. The tester will go
into the ZERO status.
START
0
3 01A
Z E R 0
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
R
E
Z
G B V = 0 . 6 2 2 V
M
T I
E
= 0 0 3 . 2 S
R
. 0 mΩ
E
R
F
=
#
0 0
0
0 0 . 0 mΩ
I
H
E
S
= 3
T
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
O
Measured Resistance
200 7mΩ
ZERO status
6. When the zero check has finished, the tester
will return back to the VIEW status. The
resistance of the test leads will be automatically
set as the Reference value.
0
3 01A
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
E
I
V
G B V =      V
M
T I
E
= 0 0 3 . 2 S
R
. 7 mΩ
E
R
F
=
#
0 0
2
0 0 . 0 mΩ
I
H
E
S
= 3
T
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
W
mΩ
Reference value
Note
Remember to replace the test leads to the proper
position on the DUT before testing.

---

## Page 75

OPERATION
75
I<SET
If SOURCE H/L terminals are open or poorly
connected, then an I<SET error will appear on the
screen. Stop the test and re-check the connection
again and try again.
Z E R 0
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
I
A
F
G B V = 5 . 6 2 2 V
M
T I
E
= 0 0 3 . 2 S
R
. 0 mΩ
E
R
F
=
#
0 0
0
0 0 . 0 mΩ
I
H
E
S
= 3
T
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
L
I<SET error message
FAIL status
<
I
S E T
R = 0
Stop the test and perform the zero check again.
Z E R 0
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
I
A
F
G B V = 5 . 6 2 2 V
M
T I
E
= 0 0 3 . 2 S
R
. 0 mΩ
E
R
F
=
#
0 0
0
0 0 . 0 mΩ
I
H
E
S
= 3
T
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
L
R = 0 error message
FAIL status
=
R
0

---

## Page 76

GPT-9000/9000A Series User Manual
76
Special MANU Test Mode (000)
Special Test
Mode Overview
When MANU number 000 is selected, the
special test mode is activated. Under the special
test mode, the voltage can be changed during a
test, in real time (ACW, DCW only). The test
function can also be changed when in READY
or VIEW status, unlike under normal operation.
Separate settings can be saved under the special
test mode for each of the testing functions:
ACW, DCW, IR and GB. This means a different
ACW, DCW, IR and GB test setup can be saved
for MANU number 000.
Sweep Function
Overview
The GPT-9901A/9902A/9903/9903A and 9904
have access to the sweep mode function. The
sweep function creates a graph of one of the
ACW, DCW, IR or GB tests in the special
manual mode. The graph will plot the output
voltage, current or resistance versus time. After
the test has been completed, the test current,
voltage or resistance at any point in time can be
viewed in the graph.
Below is an example of the resultant sweep plot
of a DCW test where a DC voltage is ramped
up to a user-defined level until the HI SET
current level has been tripped or the test time
runs out.

---

## Page 77

OPERATION
77
Test V
Meas. I
time
Start time
RAMP TIME
Legend:
Voltage:
Current
TEST time
Voltage
Current
The test items that are plotted on the sweep
graph depend on the type of test that is
performed.
TEST
Graph Test Items
ACW: Test voltage, measured current (V, I)
DCW: Test voltage, measured current (V, I)
IR:
Test voltage, measured resistance (V, R)
GB:
Test current, measured resistance (I, R)
Steps
1. Choose MANU number 000 to
enter the special test mode.
Page 39
2. The settings of a previous test can
be loaded by pressing the
corresponding soft-key in the
VIEW or READY status.
For example, if you are currently in
DCW mode, pressing the ACW
key will load the ACW settings
that were previously used in the
special manual mode.
A CW
Example:
ACW

---

## Page 78

GPT-9000/9000A Series User Manual
78
3. Set all the necessary parameters for
a test and save.
Note: A different test setup can be
saved for each test function (ACW,
DCW, IR and GB).
Pages 40~63
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
E
I
V
S T A . t = 0 0 0 0 . 1 S
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
M
M A
U
N
N A
_
0
M A N U = * * * - 0 0
m A
E
SW
E
S T A . t
P
GPT-99XX/99XXA shown.
Note
The TIMER settings can be set OFF when in the
special test mode for ACW and DCW tests.
If the TIMER settings are set to OFF, the sweep
function will not produce a graph.
Setting the Sweep
Start Time
1. When in the VIEW status, press the
STA.t key and set the starting time
for the sweep graph. Make sure
that the sweep start time is
significantly less than the test time.
This setting is only applicable for
the GPT-9901A/9902A/9903/
9903A/9904.
T A .
S
t
I R
G B
A CW
D CW
E
0
100k
V
E
I
V
S T A . t = 0 0 0 0 . 1 S
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
M
M A
U
N
N A
_
0
M A N U = * * * - 0 0
m A
E
SW
E
S T A . t
P
Start time
2. Press the EDIT/SAVE key to save
the Start time.
EDIT/SAVE

---

## Page 79

OPERATION
79
Running the Test 1. In special test mode (000), tests are
started and stopped in the same
way as for the normal manual test
mode. See page 64 for details.
Page 64
2. If required, the scroll wheel can be
used to set the voltage level in real-
time as the test is running (this
does not apply to IR or GB tests).
ACW
DCW
0.050kV ~ 5kV
0.050kV ~ 6kV
Results
Test judgments are the same as
those for the normal manual tests.
Please see the PASS/FAIL MANU
Test section for details.
Page 68
View Sweep
Graph
Unlike normal manual tests, the special test
mode also has an option to view the resultant
test as a sweep graph.
This option is only available for the
GPT-9901A/9902A/9903/9903A/9904.
Steps
1. When the test has finished, press
the SWEEP key to view the results
of the sweep in a graph.
WE E
S
P
Graph Test Items:
TEST
Primary
Secondary
ACW
Test voltage
test current
DCW
Test voltage
test current
IR
Test voltage
test resistance
GB
Test current
test resistance

---

## Page 80

GPT-9000/9000A Series User Manual
80
DCW Example
D CW
Primary item
Secondary item
I ( m A ) :
V ( k V ) :
0 . 2 0 0
0 0 . 5 1
T ( S ) :
0 0 0 4 . 5
V
I
Test Time
Cursor
STA.t time
2. Use the scroll wheel to move the
cursor on the time axis (x-axis).
The measured values for the
primary and secondary items at
that particular point in time are
shown on the left-hand side.
Remove Lines
from the Graph
1. Pressing the F5 key
will toggle the
primary test item
on/off.
2. Pressing the F6 key
will toggle the
secondary test item
on/off.
V
I
Toggle
voltage line
Toggle
current line
Example: DCW test
Exit the Results
Graph
To exit the graph, press the ESC
key. You will be returned back to
MANU mode/VIEW status.
ESC

---

## Page 81

OPERATION
81
Automatic Tests
This section describes how to create, edit and run automatic tests.
Automatic tests allow you to link together up to 16 different
MANU tests and run them sequentially. Each stored MANU test is
used as a test step when creating an AUTO test.
 Choose/Recall an Automatic Test→ from page 81
 Edit Automatic Test Settings → from page 83
 Adding a Step to the Automatic Test → from page 84
 Creating an AUTO Test File Name → from page 85
 Saving and Exiting EDIT Status → from page 86
 Automatic Test Page View → from page 87
 Running an Automatic Test → from page 90
 Automatic Test Results → from page 94
Before operating the GPT-9000/9000A please read the safety
precautions as outlined in the Set Up chapter on page 23.
Choose/Recall an Automatic Test
Background
The tester must first be put into AUTO mode to
create or run automatic tests.
Up to 100 automatic tests can saved/recalled.
Steps
1. If the tester is in MANU mode,
press and hold the MANU/AUTO
key for three seconds. This will put
the tester into Auto mode.
The tester can only switch between
AUTO and MANU mode when in
the VIEW status.
MANU/AUTO

---

## Page 82

GPT-9000/9000A Series User Manual
82
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
M A N U = * * * - 0 0 1
W
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 1 0
VIEW status
M
M A
U
N
N A
_
E
m A
Note
If the chosen automatic test has not yet been
setup, then the screen will be blank except for the
status and mode.
E
E
I
V
M A N U = * * * - 0 0 1
W
M
A U
O
T
N A
_
*
A U T O = 0 0 1 - * *
VIEW status
M
M A
U
N
N A
_
E
2. Use the scroll wheel to choose the
AUTO number.
AUTO #
001~100
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 1 0
AUTO number
m A
Note
The AUTO number can only be chosen in VIEW
status. If in the EDIT status, switch to the VIEW
status by pressing the EDIT/SAVE or ESC key.

---

## Page 83

OPERATION
83
Edit Automatic Test Settings
Background
To edit an automatic test, the tester must be in
EDIT status.
Any settings or parameters that are edited only
apply to the currently selected AUTO number.
Steps
1. Press the EDIT/SAVE key when in
VIEW status to enter the EDIT
status. This will enter the EDIT
status for the chosen AUTO
number.
EDIT/SAVE
I R
G B
m A
A CW
D CW
A D D
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
A U
O
T
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
1
A U T O = 0 0 1 - 0 0
E
I
V
W
2. The Status changes from VIEW to EDIT. The
tester is now ready to edit the current AUTO
test.
Note
Pressing the EDIT/SAVE key again will save the
settings or pressing the ESC will cancel the
settings for the current AUTO test and return back
to VIEW status.

---

## Page 84

GPT-9000/9000A Series User Manual
84
Adding a Step to the Automatic Test
Background
Up to 16 MANU tests (steps) can be added to
an automatic (AUTO) test. Each step is added
in a sequential order.
Steps
1. Press the DOWN arrow keys to
bring the cursor to the MANU
number.
I R
G B
cursor
MANU number
m A
A CW
D CW
A D D
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
1
A U T O = 0 0 1 - 0 0
2. Use the scroll wheel to choose a
MANU number to add to the
automatic test.
MANU number 001~100
3. Press the ADD soft-key to add the
selected manual test to the
automatic test as another step.
A D D
4. Repeat steps 2 and 3 for any other tests that you
wish to add to the automatic test.
Note
After 16 steps have been added to an AUTO test,
FULL will be shown on the display when you
attempt to add another step to the AUTO test.
I R
G B
m A
A CW
D CW
A D D
E
F R E Q =
0 H z
6
0
100k
V
L
U
F
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
M A
U
N
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
L
1
A U T O = 0 0 1 - 0 0

---

## Page 85

OPERATION
85
Note
The test order can be edited in the Page View
menu after the AUTO test is saved. See page 87 for
details.
Creating an AUTO Test File Name
Background
Each automatic test can have a user-defined test
file name (Default: AUTO_NAME) up to 10
characters long. See the character list below for
the allowed characters.
Character List
0 1 2 3 4 5 6 7 8 9
WX Y Z
M
V
O P
R
Q
T U
S
N
L
A B C D E F G H I J K
w x y z
m
v
o p
r
q
t u
s
n
l
a b c d e f g h i j k
+ - * / _ = : Ω? ( ) < > [ ]
Steps
1. Use the UP/DOWN arrow keys to
bring the cursor to the AUTO
number. A small cursor will also
appear under the first character of
the AUTO test file name. This is
initially set as AUTO_NAME
I R
G B
m A
A CW
D CW
A D D
E
F R E Q =
0 H z
6
0
100k
V
I
D
E
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
A U
O
T
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
1
A U T O = 0 0 1 - 0 0
cursor
AUTO test file name
2. Use the scroll wheel to scroll
through the available characters.
3. Press the LEFT/RIGHT arrow keys
to go to the next character.

---

## Page 86

GPT-9000/9000A Series User Manual
86
4. The AUTO test file name is set when the
current AUTO test is saved or when the cursor
is moved to another setting.
Note
To cancel the name changes, press the ESC key
before the cursor is moved to another setting or
the name is saved.
Saving and Exiting EDIT Status
Background
After all test steps have been added to an
automatic test, the automatic test can be saved.
Steps
1. When in EDIT status, press the
EDIT/SAVE key to save the
automatic test. After the test is
saved the tester will revert back to
VIEW status.
EDIT/SAVE
I R
G B
m A
A CW
D CW
A D D
E
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
M
A U
O
T
N A
_
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
1
A U T O = 0 0 1 - 0 0
I
D
E
T
2. The status changes from EDIT to VIEW.
Note
Pressing the EDIT/SAVE key again will return the
tester back to EDIT status for the selected AUTO
test.

---

## Page 87

OPERATION
87
Automatic Test Page View
Background
Pressing the PAGE key will show an overview
of the tests for the currently selected automatic
test when in the VIEW status. The Page View
will show the order of the AUTO test steps as
well as the manual file name, function, test
voltage/current and HI/LO SET limits.
Steps
1. Ensure the tester has had an
automatic test saved and the tester
is in AUTO mode/VIEW status.
Page 81
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
VIEW status
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 1 0
AUTO mode
m A
2. Press the PAGE key to bring up the
Page view of the AUTO test.
All the test steps are shown on the
bottom of the screen along with the
corresponding MANU numbers.
The top of the screen shows the
selected MANU test file name and
the settings (test function, test
voltage, HI/LO SET).
PAGE

---

## Page 88

GPT-9000/9000A Series User Manual
88
A CW = 0 .
0 0 k
1
O V E
M
WA P
S
K I P
S
cursor
D E L
E
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 0 1
M A N U _ N
M E
A
V
H
# 0 1 : 0 1 0
# 0 2 : 0 0 1
# 0 3 : 0 0 3
# 0 4 : 0 0
# 0 5 : 0 0 7
# 0 6 : 0 0 3
# 0 7 : 0 3 8
# 0 8 : 0 0
# 0 9 :
# 1 0 :
# 1 1 :
# 1 2 :
# 1 3 :
# 1 4 :
# 1 5 :
# 1 6 :
Selected
MANU test
file name
Test step
AUTO test file name
MANU test for the
corresponding step
1 . 0 0 m
E
S
= 0
T
_
I
Editing
When in the Page View, the automatic test steps
can be edited. Steps can be deleted, skipped,
moved or swapped.
Moving a Step
1. Use the UP/DOWN and
LEFT/RIGHT arrow keys to move
the cursor to the test step you wish
to move.
2. Press the MOVE soft-key.
O V E
M
3. Use the UP/DOWN and
LEFT/RIGHT arrow keys to move
the cursor to the destination step.
4. Press the MOVE soft-key again.
The manual test will be moved to
the destination step. The remaining
steps will move up/down to fill
the empty step.
O V E
M
A CW = 0 .
0 0 k
1
O V E
M
WA P
S
K I P
S
D E L
E
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 0 1
M A N U _ N
M E
A
# 0 1 : 0 1 0
# 0 2 : 0 0 1
# 0 3 : 0 0 3
# 0 4 : 0 0 4
# 0 5 : 0 0 7
# 0 6 : 0 0 3
# 0 7 : 0 3 8
# 0 8 : 0 0 5
# 0 9 :
# 1 0 :
# 1 1 :
# 1 2 :
# 1 3 :
# 1 4 :
# 1 5 :
# 1 6 :
1 . 0 0 m A
H
I
E
S
= 0
T
_
V

---

## Page 89

OPERATION
89
Swapping Two
Steps
1. Use the UP/DOWN and
LEFT/RIGHT arrow keys to move
the cursor to the test step you wish
to swap.
2. Press the SWAP soft-key.
WA P
S
3. Use the UP/DOWN and
LEFT/RIGHT arrow keys to move
the cursor to the second step.
4. Press the SWAP soft-key again.
The tests will be swapped with
each other.
WA P
S
A CW = 0 .
0 0 k
1
1 . 0 0 m A
H
I
E
S
= 0
T
_
V
O V E
M
WA P
S
K I P
S
D E L
E
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 0 1
M A N U _ N
M E
A
# 0 1 : 0 1 0
# 0 2 : 0 0 1
# 0 3 : 0 0 3
# 0 4 : 0 0 4
# 0 5 : 0 0 7
# 0 6 : 0 0 3
# 0 7 : 0 3 8
# 0 8 : 0 0 5
# 0 9 :
# 1 0 :
# 1 1 :
# 1 2 :
# 1 3 :
# 1 4 :
# 1 5 :
# 1 6 :
Skip a Test Step
1. Use the UP/DOWN and
LEFT/RIGHT arrow keys to move
the cursor to the test step you wish
to skip.
2. Press the SKIP soft-key.
K I P
S
3. The step will have an asterisk
beside the MANU number.
A CW = 0 .
0 0 k
1
1 . 0 0 m A
H
I
E
S
= 0
T
_
V
O V E
M
WA P
S
K I P
S
D E L
E
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 0 1
M A N U _ N
M E
A
# 0 1 : 0 1 0
# 0 2 : 0 0 1
# 0 3 : 0 0 3
# 0 4 : 0 0 4
# 0 5 : 0 0 7
# 0 6 : 0 0 3
# 0 7 : 0 3 8
# 0 8 : 0 0 5
# 0 9 :
# 1 0 :
# 1 1 :
# 1 2 :
# 1 3 :
# 1 4 :
# 1 5 :
# 1 6 :
*
Note
The next time the automatic test is run, the
steps with asterisks will be skipped.

---

## Page 90

GPT-9000/9000A Series User Manual
90
Delete a Test Step 1. Use the UP/DOWN and
LEFT/RIGHT arrow keys to move
the cursor to the test step you wish
to delete.
2. Press the DEL soft-key.
D E L
3. The step will be deleted.
Save Changes
and Exit
To save the changes made in Page
View, press the EDIT/SAVE key.
You will be returned back to
AUTO mode/VIEW status.
EDIT/SAVE
Cancel and Exit
Page View
To cancel any changes and to exit
the Page View, press the ESC key.
You will be returned back to
AUTO mode/VIEW status.
ESC
Running an Automatic Test
Background
An automatic test can be run when the tester is
in READY status.
Note
The tester cannot start to run an AUTO test
under the following conditions:
 Any protection modes have been tripped.
 The INTERLOCK function is ON and the
Interlock key is not inserted in the signal I/O
port (page 110).
 The STOP signal has been received remotely.
If Double Action is ON, ensure the START

---

## Page 91

OPERATION
91
button is pressed immediately after the STOP
button (<0.5s).
Warning
Do not touch any terminals, test leads or the DUT
when a test is running.
Steps
1. Ensure the tester is in VIEW status.
Save the automatic test if
necessary.
Page 81
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 1 0
VIEW status
m A
2. Press the STOP button to put the
tester into the READY status.
STOP
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
A
E
R
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
Y
READY status
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 1 0
D
m A
3. The READY indicator will be lit
blue when in the READY status.
READY
4. Press the START button when the
tester is in the READY status. The
AUTO test starts automatically and
the display changes to TEST status.
START

---

## Page 92

GPT-9000/9000A Series User Manual
92
5. The TEST indicator will be lit
orange when in the TEST status.
TEST
6. Each test will start by showing the remaining
ramp up time, followed by the remaining test
time. Each test will be tested in sequence until
the last test has finished or the test is stopped.
I R
G B
A CW
D CW
F R E Q =
0 H z
6
0
100k
V
S
E
T
M
T I
E
= 0 0 3 . 2 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
T
remaining TIMER time
00 37m
A
remaining RAMP    time
E
M
A U
O
T
N A
_
1
A U T O = 0 0 1 - 0 0
PASS/FAIL HOLD 1. If Pass Hold is set to ON or Fail Mode is set to
HOLD for a manual test, then the tester will
“hold” the testing after a Pass/Fail result for
that particular test. See page 54, 56 for details.
I R
G B
A CW
D CW
F R E Q =
0 H z
6
0
100k
V
L
O
H
M
T I
E
= 0 0 3 . 2 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
D
00 37m
A
E
M
A U
O
T
N A
_
1
A U T O = 0 0 1 - 0 0
HOLD status
2. The PASS or FAIL indicator will
also be lit. The buzzer will NOT
sound.
PASS
FAIL
3. To continue to the next test after
HOLD is displayed on-screen,
press the START button.
START

---

## Page 93

OPERATION
93
4. To stop the test when HOLD is
displayed on-screen, press the
STOP button.
STOP
Note
When in HOLD status, only the START and STOP
buttons can be pressed, all other keys are disabled.
Stop a Running
Test
1. To stop the AUTO test at any time
when it is running, press the STOP
button. The AUTO test will stop
immediately. When the STOP
button is pressed, a judgment is
not made on the current test and
any remaining tests are aborted.
All panel keys except the STOP
and START buttons are locked
when the tester has been stopped.
All the results up until when the
AUTO test was stopped are shown
on-screen. See page 94 for more
details on automatic test results.
STOP
E
M
A U
O
T
N A
_
*
A U T O = 0 0 1 - * *
# 0 1 : F A I
# 0 2 : P A S
# 0 3 : S T O
# 0 4 : - - -
# 0 5 : - - -
# 0 6 : - - -
# 0 7 : - - -
# 0 8 : - - -
# 0 9 :
# 1 0 :
# 1 1 :
# 1 2 :
# 1 3 :
# 1 4 :
# 1 5 :
# 1 6 :
L
-
S
-
P
-
-
-
Example of an automatic test that has been
stopped. Dashes (-) indicate aborted test steps.
2. To put the tester back into READY
status, press the STOP button
again.
STOP

---

## Page 94

GPT-9000/9000A Series User Manual
94
Exit Testing
To exit testing, press the
MANU/AUTO key when the
tester is in the READY status. The
tester will revert to the VIEW
status for the current automatic
test.
MANU/AUTO
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 1 0
m A
Automatic Test Results
Background
If all the test steps are allowed to run to
completion (the AUTO test is not stopped or a
protection setting is not tripped) then the tester
will judge each step as either PASS or FAIL.
This is shown as a table after the automatic test
has finished running. If the test has been
stopped, then any remaining tests will not be
run and thus the AUTO test will not finish
running.
Overview
P A S
P A S
S
S
P A S
S K I
S
P
E
M
A U
O
T
N A
_
1
A U T O = 0 0 1 - 0 0
# 0 1 :
# 0 2 :
# 0 3 :
# 0 4 : P A S
# 0 5 :
# 0 6 :
# 0 7 :
# 0 8 : S T O
# 0 9 :
# 1 0 :
# 1 1 :
# 1 2 :
# 1 3 :
# 1 4 :
# 1 5 :
# 1 6 :
S
P
F A I
F A I
L
L
FAIL judgment
PASS judgment
skipped step
step stopped
Note
The PASS/FAIL judgment for an automatic test
as a whole depends on the results of all the
steps (manual tests) that compose the automatic
test:
 Each step must be passed for a PASS judgment

---

## Page 95

OPERATION
95
(excluding skipped tests).
 A FAIL result for a single step will result in
FAIL for the whole automatic test.
 A STOP. No step can be stopped for a
PASS/FAIL judgment to be made. In other
words, if a test is stopped, it is judged as neither
PASS nor FAIL.
 No step can contain an ERROR or ILOCK
message.
E R R
P A S
O
S
P A S
S K I
S
P
E
M
A U
O
T
N A
_
1
A U T O = 0 0 1 - 0 0
# 0 1 :
# 0 2 :
# 0 3 :
# 0 5
# 0 6
# 0 7
# 0 8
S T O
P
I L O
F A I
C
L
ILOCK message
ERROR message
R
K
ERROR: Indicates that V, I or R is not correct.
This usually occurs if the testing leads are not
properly connected.
ILOCK: Indicates that the interlock key is
disconnected (if configured to be used).
PASS Judgment
When all the tests have been
judged as PASS, the PASS
indicator will be lit green and the
buzzer will sound.
PASS
P A S
P A S
S
S
P A S
P A S
S
S
E
M
A U
O
T
N A
_
*
A U T O = 0 0 1 - * *
# 0 1 :
# 0 2 :
# 0 3 :
# 0 4 : P A S
# 0 5 :
# 0 6 :
# 0 7 :
# 0 8 : P A S
# 0 9 :
# 1 0 :
# 1 1 :
# 1 2 :
# 1 3 :
# 1 4 :
# 1 5 :
# 1 6 :
S
S
P A S
P A S
S
S
Note
The Pass Sound setting must to set to ON for the
buzzer to sound (page 99).
FAIL Judgment
When any of the tests have been
judged as FAIL, the FAIL indicator
will be lit red and the buzzer will
sound.
FAIL

---

## Page 96

GPT-9000/9000A Series User Manual
96
P A S
P A S
S
S
P A S
F A I
S
L
E
M
A U
O
T
N A
_
*
A U T O = 0 0 1 - * *
# 0 1 :
# 0 2 :
# 0 3 :
# 0 4 : P A S
# 0 5 :
# 0 6 :
# 0 7 :
# 0 8 : P A S
# 0 9 :
# 1 0 :
# 1 1 :
# 1 2 :
# 1 3 :
# 1 4 :
# 1 5 :
# 1 6 :
S
S
P A S
F A I
S
L
Note
The Fail Sound setting must to set to ON for the
buzzer to sound (page 99).
View Results
1. When the PASS or FAIL overview
table is shown on the screen, turn
the scroll wheel right to scroll
through each test step.
I R
G B
A CW
D CW
F R E Q =
0 H z
6
0
100k
V
S
A
P
M
T I
E
= 0 0 3 . 2 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 0 S
0
A M P
=
R
S
00 37m
A
E
M
M A
U
N
N A
_
3
S T E P :
0 2 - 0 0
PASS/FAIL result
step number
MANU number for
current step
2. Turn the scroll wheel left to return
back to the overview table.
Return to Ready
Status
1. The PASS/FAIL results will be
held on the screen until the STOP
button is pressed.
2. To put the tester back into READY
status, press the STOP button
(twice for a fail result).
STOP
3. The READY indicator will be lit
blue in the READY status.
READY

---

## Page 97

OPERATION
97
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
A
E
R
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
Y
READY status
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 1 0
D
m A
Exit Testing
To exit testing, press the
MANU/AUTO key when the
tester is in the READY status. The
tester will revert to the VIEW
status.
MANU/AUTO
I R
G B
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 1 0
m A
PASS Timing
Diagram
Output V
time
START
TEST
PASS
step 1 ~ step 16
FAIL Timing
Diagram
Output V
time
START
TEST
FAIL
step 1 ~ step 16

---

## Page 98

GPT-9000/9000A Series User Manual
98
Common Utility Settings
The Common Utility settings are system-wide settings that apply to
both MANU tests and AUTO tests.
The Common Utility menu includes the following settings:
 LCD settings → from page 98.
 Buzzer Settings → from page 99.
 Interface Settings → from page 100.
 Control settings → from page 102.
LCD Settings
Description
The LCD settings include contrast and
brightness controls.
Steps
1. Ensure the tester is in VIEW status.
Save the current test if necessary.
Page 63
I R
G B
E
A CW
D CW
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
M
M A
U
N
N A
_
0
M A N U = * * * - 0 0
m A
VIEW status
2. Press the UTILITY key.
UTILITY
3. Press the LCD soft-key to bring up
the LCD Common Utility menu.
L C D
L C D  C o
t r a
n
L C D  B r
g h t
i
n
s
e
L C D
B U Z Z
N T E
I
R
C T R L
s : B R I G H
T
s t : 5
M
O
C
MO
U
N
T I L I T Y

---

## Page 99

OPERATION
99
4. Use the UP/DOWN arrow keys to
choose a menu item: LCD
Contrast, LCD Brightness.
5. Use the scroll wheel to select a
parameter for the chosen menu
item.
LCD Contrast
LCD Brightness
1(low) ~ 8(high)
BRIGHT, DARK
6. Press EDIT/SAVE to save the
settings and exit to VIEW status.
EDIT/SAVE
Note
The ESC key can be pressed at any time to cancel
and exit back to VIEW status.
Buzzer Settings
Description
The Buzzer settings allow you to set whether
the buzzer will sound for PASS/FAIL
judgments. The buzzer time can also be set for
the PASS/FAIL judgments. The buzzer settings
are system-wide.
Steps
1. Ensure the tester is in VIEW status.
Save the current test if necessary.
Page 63
I R
G B
E
A CW
D CW
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
M
M A
U
N
N A
_
0
M A N U = * * * - 0 0
m A
VIEW status
2. Press the UTILITY key.
UTILITY

---

## Page 100

GPT-9000/9000A Series User Manual
100
3. Press the BUZZ soft-key to bring
up the Buzzer Common Utility
menu.
B U Z
Z
L C D
B U Z Z
N T E
I
R
C T R L
M
O
C
MO
U
N
T I L I T Y
P a s s  S
u n d
o
:
N
O
F a i l
S
u n d
o
:
F
O
F
T I M E : 0
0 . 5
0
S
4. Use the UP/DOWN arrow keys to
choose a menu item: Pass Sound or
Fail Sound.
5. Use the scroll wheel to select a
parameter for the chosen menu
item.
Pass Sound
Fail Sound
ON (000.2s~999.9s), OFF
ON (000.2s~999.9s), OFF
6. Press EDIT/SAVE to save the
settings and exit to the VIEW
status.
EDIT/SAVE
Note
When in automatic tests, the Pass Sound and Fail
Sound settings only apply to the overall PASS/FAIL
of the overall automatic test, not each test step
that make up the automatic tests.
Note
The ESC key can be pressed at any time to cancel
and exit back to VIEW status.
Interface Settings
Description
The interface settings choose the remote
interface configuration. USB, RS232 and GPIB
(optional) can be selected.

---

## Page 101

OPERATION
101
Steps
1. Ensure the tester is in VIEW status.
Save the current test if necessary.
Page 63
I R
G B
E
A CW
D CW
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
M
M A
U
N
N A
_
0
M A N U = * * * - 0 0
m A
VIEW status
2. Press the UTILITY key.
UTILITY
3. Press the INTER soft-key to bring
up the Interface Common Utility
menu.
N T E
I
R
I n t
L C D
B U Z Z
N T E
I
R
C T R L
M
O
C
MO
U
N
T I L I T Y
B
u d :
a
1 1 5 2 0
0
R S 2 3 2
f a c
:
e
e r
4. Use the scroll wheel to select USB,
RS232 or GPIB.
5. For RS232 or GPIB, use the
UP/DOWN arrow keys to choose
Baud or Address.
6. Use the scroll wheel to select the
baud rate or GPIB address.
Baud
GPIB address
9600, 19200, 38400, 57600,
115200
0~30

---

## Page 102

GPT-9000/9000A Series User Manual
102
7. Press EDIT/SAVE to save the
settings and exit to VIEW status.
EDIT/SAVE
Note
Ensure the baud rate settings or GPIB address
matches the host machine.
Note
The ESC key can be pressed at any time to cancel
and exit back to VIEW status.
Control Settings
Description
The Control settings are accessed in the
COMMON UTILITY menu. The Control
settings include: Start Control, Double Action,
Key Lock and Interlock.
Start Control is used to determine how a test is
started. Tests can be started via the front panel
(START/STOP buttons), from a remote
controller or via the SIGNAL I/O port.
The Double Action function is a safety feature
used to prevent accidentally starting a test.
Normally to start a test, the START button is
pressed when the tester is in the READY status.
To start a test when Double Action is ON, the
STOP button must first be pressed, followed by
the START button within 500ms.
Key Lock disables the front panel keys from
changing the test number, mode or testing
parameters. Only the Utility menu and any
keys required for testing are not disabled.

---

## Page 103

OPERATION
103
The Interlock function is a safety feature. The
interlock function prevents a test from running,
unless the interlock pins on the signal I/O port
connector are shorted. The included interlock
key can be used for this purpose. See page 110
for details.
Steps
1. Ensure the tester is in VIEW status.
Save the current test if necessary.
Page 63
I R
G B
E
A CW
D CW
F R E Q =
0 H z
6
0
100k
V
E
I
V
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
W
M
M A
U
N
N A
_
0
M A N U = * * * - 0 0
m A
VIEW status
2. Press the UTILITY key.
UTILITY
3. Press the CTRL soft-key to bring
up the Control Common Utility
menu.
T R L
C
K e y  L o
k : O
c
F
F
S t a r t
t r l
C
D o u b l e
A c t
i
n
o
L C D
B U Z Z
N T E
I
R
C T R L
:
: F R O N T
P A N
M
O
C
MO
U
N
T I L I T Y
E L
F
O
F
I N T E R L
C K :
O
O
F
F
4. Use the UP/DOWN arrow keys to
choose a menu item: Start Ctrl,
Double Action, Key Lock or
INTERLOCK.
5. Use the scroll wheel to select
setting for the chosen menu item.

---

## Page 104

GPT-9000/9000A Series User Manual
104
Start Ctrl
Double Action
Key Lock
INTERLOCK
FRONT PANEL, REMOTE
CONNECT, SIGNAL IO
ON, OFF
ON, OFF
ON, OFF
6. Press EDIT/SAVE to save the
settings and exit to VIEW status.
EDIT/SAVE
Note
The Double Action setting is ignored when the
GPT-9000/9000A is being controlled remotely
using the USB, RS232 or GPIB interfaces.
Note
If a test is started with INTERLOCK ON, but the
interlock signal I/O pins are not shorted (either
with the included interlock key or manually), the
INTERLOCK OPEN message will be displayed,
preventing the test from starting.
I R
G B
m A
A CW
D CW
E
F R E Q =
0 H z
6
0
100k
V
A
E
R
M
T I
E
= 0 0 1 . 0 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
D
M
M A
U
N
N A
_
2
M A N U = * * * - 0 0
Y
I N T E R L O C K  O P E N
Interlock open message

---

## Page 105

EXTERNAL CONTROL
105
EXTERNAL CONTROL
The External Control chapter covers the
REMOTE terminal and the SIGNAL I/O port.
External Control Overview .............................................. 106
Remote Terminal Overview ................................................................. 106
Remote Controller Operation .............................................................. 107
SIGNAL I/O Overview ........................................................................ 108
Using the SIGNAL I/O to Start/Stop Tests ...................................... 110
Using the Interlock Key ........................................................................ 111

---

## Page 106

GPT-9000/9000A Series User Manual
106
External Control Overview
The External Control section describes the front panel REMOTE
terminal connection and the rear panel SIGNAL I/O port.
Remote Terminal Overview
Overview
The REMOTE terminal connector is a standard
5-pin DIN terminal suitable for a remote
controller.
WARNING
Keep any cables that are connected to the
REMOTE terminal away from the HIGH VOLTAGE
and RETURN terminals.
Pin Assignment
and Connection
REMOTE
1
4
2
5
3
RMT_START
RMT_STOP
Pin
Pin name
Description
1
RMT_STOP
Remote Stop signal
2
COM
Common line
3
Not used
4
RMT_START
Remote Start signal
5
Not used
Signal Properties
High level input voltage
2.4V~3.3V
Low level input voltage
0~0.8V
Input period
minimum of 1ms

---

## Page 107

EXTERNAL CONTROL
107
Remote Controller Operation
Description
The GPT-9000/9000A accepts external remote
controllers with a START and STOP button. To
use the REMOTE terminal, the
GPT-9000/9000A must first be configured to
accept a remote controller.
Operating a remote controller is the same as
operating the START and STOP buttons on the
front panel.
Steps
1. Insert the lead of remote controller
into the REMOTE terminal.
REMOTE
2. Configure the Start Ctrl option to
REMOTE CONNECT in the
Common Utility menu.
Page 102
3. The tester will now only be able to
start a test using a remote
controller.
NOTE
Even if the GPT-9000/9000A is configured to use
the REMOTE CONNECT option, the STOP button
on the front panel can still be used to stop a test.
4. To return the operation control to
the front panel, configure the Start
Ctrl option to FRONT PANEL.
Page 102

---

## Page 108

GPT-9000/9000A Series User Manual
108
SIGNAL I/O Overview
Overview
The SIGNAL I/O port can be used to remotely
start/stop tests and monitor the test status of
the instrument. The SIGNAL I/O port is also
used for the interlock function (page 102).
The SIGNAL I/O port uses a DB-9 pin female
connector.
Pin Assignment
6
9
7 8
1 2 3 4 5
Pin name
Pin  Description
INTERLOCK1
1
When INTERLOCK is ON, a test is only allowed
to start when both INTERLOCK pins are shorted.
INTERLOCK2
2
INPUT_COM
3
Common input line
INPUT_START
4
Start signal input
INPUT_STOP
5
Stop signal input
OUTPUT_TEST
6
Indicates that a test is in progress
OUTPUT_FAIL
7
Indicates that a test has failed
OUTPUT_PASS
8
Indicates that a test has passed
OUTPUT_COM
9
Common output line
Interlock
connection
PIN 2 INTERLOCK2
PIN 1 INTERLOCK1
Input Connection
PIN 5 INPUT_STOP
PIN 3 INPUT_COM
PIN 4 INPUT_START

---

## Page 109

EXTERNAL CONTROL
109
Output
Connection
PIN 6 OUTPUT_TEST
PIN 9 OUTPUT_COM
PIN 8 OUTPUT_PASS
PIN 7 OUTPUT_FAIL
Signal Properties
Input Signals
High level input voltage
5V ~ 32V
Low level input voltage
0V ~ 1V
Low level input current
Maximum of -5mA
Input period
Minimum of 1ms
Output Signals
Output Type
Relay form A
Output Rated Voltage
30VDC
Maximum output current
0.5A
Input Stop and
Input Start
Timing
INPUT_STOP
INPUT_START

---

## Page 110

GPT-9000/9000A Series User Manual
110
Using the SIGNAL I/O to Start/Stop Tests
Background
To use the SIGNAL I/O port the Start Ctrl
settings have to be set to SIGNAL I/O in the
Common Utility menu.
Panel operation
1. Set the Start Ctrl option to SIGNAL
I/O.
Page 102
2. Connect the Input/Output signals
to the SIGNAL I/O port.
3. To start the testing, short the
INPUT_STOP and INPUT_COM
line for a minimum of 1ms to put
the tester into READY status.
4. To start the testing, short the
INPUT_START and INPUT_COM
lines for a minimum of 1ms.
5. To stop the testing, temporarily
short the INPUT_STOP and
INPUT_COM line again.
NOTE
Even if the GPT-9000/9000A is configured to use
the SIGNAL I/O interface, the STOP button on the
front panel can still be used to stop a test.

---

## Page 111

EXTERNAL CONTROL
111
Using the Interlock Key
Background
When the INTERLOCK function is set to ON,
tests are only allowed to start when both
Interlock pins on the signal I/O port are
shorted. Using the Interlock key will short the
INTERLOCK1 and INTERLOCK2 pins on the
signal I/O port.
See page 108 for the Signal I/O pin assignment.
Panel operation
1. Insert the Interlock
key into the SIGNAL
I/O port on the rear
panel.
2. Set the INTERLOCK option to ON
in the Common Utility.
Page 102
Note
With INTERLOCK set to ON, the tester can now
only start a test when the Interlock key is
connected. Do not remove the interlock after
starting a test. It must be connected after a test
has started or is running.
Set INTERLOCK to OFF to disable this feature.

---

## Page 112

GPT-9000/9000A Series User Manual
112
REMOTE CONTROL
This chapter describes basic configuration of
IEEE488.2 based remote control. The remote
interface supports USB, RS232 and GPIB.
Interface Configuration .................................................. 113
Command Syntax ........................................................... 117
Command List ................................................................ 120
Error Messages .............................................................. 161

---

## Page 113

REMOTE CONTROL
113
Interface Configuration
USB Remote Interface
USB
Configuration
PC side
connector
Type A, host
GPT-9XXX side
connector
Rear panel Type A
USB Class
CDC (communications device
class) (VCP, Virtual Com Port)
Panel operation
1. Connect the USB cable to the rear
panel USB A port.
2. Set the interface to USB from the
Common Utility menu.
Page 100
Note
When USB is used for remote control, an RS232
port is simulated. Check the Windows Device
Manager for the baud rate and other RS232
settings. Check the RS232 configuration below for
more details.
Note the baud rate is fixed to 115200 baud when
using the USB interface.
RS232 Remote Interface
RS232
Configuration
Connection
Null modem cable
Baud rate
9600, 19200, 38400, 57600,
115200
Parity
None
Data bits
8

---

## Page 114

GPT-9000/9000A Series User Manual
114
Stop bit
1
Flow control
None
Pin Assignment
1 2 3 4 5
6 7 8 9
1: No connection
2: RxD (Receive Data)
3: TxD (Transmit Data)
4: No connection
5: GND
6-9: No connection
Connection
PC
Tester
DB9 Pin
Signal
Signal
DB9Pin
2
RxD
TxD
3
3
TxD
RxD
2
5
GND
GND
5
Panel operation
1. Connect the Null modem cable to
the rear panel RS232 port.
RS232
2. Set the interface to RS232 from the
Common Utility menu.
Page 100
GPIB Remote Interface
GPIB
Configuration
Address
0-30
Panel operation
1. Connect the GPIB cable to the
rear panel GPIB port.
GPIB
2. Set the interface to GPIB and set
the GPIB address from the
Common Utility menu.
Page 100

---

## Page 115

REMOTE CONTROL
115
USB/RS232 Remote Control Function Check
Functionality
check
Invoke a terminal application such as Hyper
Terminal.
To check the COM port number and other
settings, see the Device Manager in the PC. For
WinXP; Control panel → System → Hardware
tab.
Run this query command via the terminal after
the instrument has been configured for USB or
RS232 remote control (page 113, 113).
* idn?
This should return the Model number, Serial
number, and Firmware version in the following
format:
GPT-9803, XXXXXXXXXXXX, V1.00
Model number : GPT-9803
Serial number :12 character serial number
Firmware version : V1.00
 ^j can be used as the terminal character when
entering the queries/commands from a terminal
application.

---

## Page 116

GPT-9000/9000A Series User Manual
116
Display
When the panel is being remotely controlled via
the USB, RS232 or GPIB interfaces, RMT will be
displayed on the screen.
I R
G B
A CW
D CW
F R E Q =
0 H z
6
0
100k
V
T
M
R
M
T I
E
= 0 0 3 . 2 S
R
0 0 m A
E
R
F
=
#
0 .
0
1 . 0 0 m A
I
H
E
S
= 0
T
0 0 . 1 S
0
A M P
=
R
2
M A
U
N
0 0
_
2
M A N U = * * * - 0 0
m
A
Return to Panel Control
Background
When the instrument is remotely controlled all
panel keys except the STOP button are
disabled.
Steps
1. When RMT is on the display, press
the STOP button. The panel goes to
the READY status.
STOP
2. From the READY status the tester
can go into one of two states: TEST
or VIEW.
 To put the tester into VIEW status,
press the MANU/AUTO key.
 To put the tester in TEST status,
press the START button. This will
start the manual test/automatic
test. For more details on running a
manual test or automatic test, see
pages 64 and 90, respectively.
MANU/AUTO
START
Note
To put the tester back to RMT, simply issue another
remote control command.

---

## Page 117

REMOTE CONTROL
117
Command Syntax
Compatible
Standard
IEEE488.2
Partial compatibility
SCPI, 1999
Partial compatibility
Command
Structure
SCPI commands follow a tree-like structure,
organized into nodes. Each level of the
command tree is a node. Each keyword in an
SCPI command represents each node in the
command tree. Each keyword (node) of an SCPI
command is separated by a colon (:).
For example, the diagram below shows an SCPI
sub-structure and a command example.
MANU
ACW
CLOSet
VOLTage
CHISet
MANU:ACW:VOLTage
Command types
There are a number of different instrument
commands and queries. A command sends
instructions or data to the unit and a query
receives data or status information from the
unit.
Command types
Setting
A single or compound
command with/without a
parameter
Example
MANU:STEP 1

---

## Page 118

GPT-9000/9000A Series User Manual
118
Query
A query is a simple or
compound command
followed by a question mark
(?). A parameter (data) is
returned.
Example
MANU:ACW:VOLTage?
Command Forms
Commands and queries have two different
forms, long and short. The command syntax is
written with the short form of the command in
capitals and the remainder (long form) in lower
case.
The commands can be written in capitals or
lower-case, just so long as the short or long
forms are complete. An incomplete command
will not be recognized.
Below are examples of correctly written
commands.
Long form
SYSTem:BUZZer:KEYSound
SYSTEM:BUZZER:KEYSOUND
system:buzzer:keysound
Short form
SYST:BUZZ:KEYS
syst:buzz:keys
Command
Format
1
3
2
MANU:STEP 100
1. Command header
2. Space
3. Parameter
Parameters
Type
Description
Example
<Boolean>
Boolean logic
0, 1
<NR1>
integers
0, 1, 2, 3
<NR2>
decimal
numbers
0.1, 3.14, 8.5

---

## Page 119

REMOTE CONTROL
119
<NR3>
floating point
4.5e-1, 8.25e+1
<NRf>
any of NR1, 2, 3 1, 1.5, 4.5e-1
<string>
ASCII text
string
TEST_NAME
Message
Terminator
CR, LF
Carriage Return, Line feed code

---

## Page 120

GPT-9000/9000A Series User Manual
120
Command List
System
Commands
SYSTem:LCD:CONTrast ......................................... 123
SYSTem:LCD:BRIGhtness ....................................... 123
SYSTem:BUZZer:PSOUND..................................... 124
SYSTem:BUZZer:FSOUND ..................................... 124
SYSTem:BUZZer:PTIMe .......................................... 124
SYSTem:BUZZer:FTIMe .......................................... 125
SYSTem:ERRor ......................................................... 125
SYSTem:GPIB:VERSion ........................................... 126
Function
Commands
FUNCtion:TEST ........................................................ 127
MEASure<x> ............................................................ 128
MAIN:FUNCtion ...................................................... 129
Manual
Commands
MANU:STEP ............................................................. 131
MANU:NAME .......................................................... 131
MANU:INITial .......................................................... 131
MANU:RTIMe .......................................................... 132
MANU:EDIT:MODE ................................................ 132
MANU:ACW:VOLTage .......................................... 133
MANU:ACW:CHISet ............................................... 134
MANU:ACW:CLOSet .............................................. 134
MANU:ACW:TTIMe................................................ 135
MANU:ACW:FREQuency ...................................... 136
MANU:ACW:REF .................................................... 136
MANU:ACW:ARCCurrent ..................................... 137
MANU:DCW:VOLTage .......................................... 137
MANU:DCW:CHISet ............................................... 138
MANU:DCW:CLOSet .............................................. 138
MANU:DCW:TTIMe ................................................ 139
MANU:DCW:REF .................................................... 140
MANU:DCW:ARCCurrent ..................................... 140
MANU:IR:VOLTage ................................................ 141
MANU:IR:RHISet ..................................................... 141
MANU:IR:RLOSet .................................................... 142

---

## Page 121

REMOTE CONTROL
121
MANU:IR:TTIMe ...................................................... 142
MANU:IR:REF .......................................................... 143
MANU:GB:CURRent ............................................... 143
MANU:GB:RHISet ................................................... 144
MANU:GB:RLOSet .................................................. 144
MANU:GB:TTIMe .................................................... 144
MANU:GB:FREQuency ........................................... 145
MANU:GB:REF ......................................................... 145
MANU:GB:ZEROCHECK ....................................... 146
MANU:UTILity:ARCMode ..................................... 146
MANU:UTILity:PASShold ...................................... 147
MANU:UTILity:FAILmode .................................... 147
MANU:UTILity:MAXHold ..................................... 147
MANU:UTILity:GROUNDMODE ......................... 148
MANU<x>:EDIT:SHOW ......................................... 148
Sweep
Commands
SWEEP:DATA:STATus............................................ 149
SWEEP<X>:DATA:SHOW ...................................... 150
SWEEP:GRAPh:SHOW ........................................... 151
SWEEP :GRAPh:LINE ............................................. 151
SWEEP:STARt:TIME ................................................ 152
Auto Commands
AUTO:STEP ............................................................... 153
AUTO<x>:PAGE:SHOW ......................................... 154
AUTO:PAGE:MOVE ................................................ 154
AUTO:PAGE:SWAP ................................................ 155
AUTO:PAGE:SKIP ................................................... 155
AUTO:PAGE:DEL .................................................... 156
AUTO:NAME ........................................................... 156
AUTO:EDIT:ADD .................................................... 157
TESTok:RETurn ........................................................ 157
* SRE ............................................................................ 158
Common
Commands
* CLS ............................................................................ 159
* IDN ........................................................................... 159

---

## Page 122

GPT-9000/9000A Series User Manual
122
Remote
Commands
* RMTOFF ................................................................... 160
Special Functions Inter Lock Key Open ................................................ 160

---

## Page 123

REMOTE CONTROL
123
System Commands
SYSTem:LCD:CONTrast ...................................................................... 123
SYSTem:LCD:BRIGhtness .................................................................... 123
SYSTem:BUZZer:PSOUND .................................................................. 124
SYSTem:BUZZer:FSOUND .................................................................. 124
SYSTem:BUZZer:PTIMe ....................................................................... 124
SYSTem:BUZZer:FTIMe ....................................................................... 125
SYSTem:ERRor ...................................................................................... 125
SYSTem:GPIB:VERSion ........................................................................ 126
SYSTem:LCD:CONTrast
Set
Query
Description
Sets the contrast of the LCD display from 1 (low)
to 8 (bright).
Syntax
Query Syntax
SYSTem:LCD:CONTrast <NR1>
SYSTem:LCD:CONTrast?
Parameter/
Return parameter
<NR1>
1~8
Example
SYST:LCD:CONT 5
Sets the display contrast to 5.
SYSTem:LCD:BRIGhtness
Set
Query
Description
Sets the brightness of the LCD display from
1(dark) to 2(bright).
Syntax
Query Syntax
SYSTem:LCD:BRIGhtness <NR1>
SYSTem:LCD:BRIGhtness?
Parameter/
Return parameter
<NR1>
1 (dark), 2 (bright)
Example
SYST:LCD:BRIG 2
Sets the display brightness to bright.

---

## Page 124

GPT-9000/9000A Series User Manual
124
SYSTem:BUZZer:PSOUND
Set
Query
Description
Turns the buzzer sound on or off for a PASS
judgment.
Syntax
Query Syntax
SYSTem:BUZZer:PSOUND{ON|OFF}
SYSTem:BUZZer:PSOUND ?
Parameter/
Return parameter
ON
PASS Sound on.
OFF
PASS Sound off.
Example
SYST:BUZZ:PSOUND ON
Turns the buzzer sound on for PASS judgments.
SYSTem:BUZZer:FSOUND
Set
Query
Description
Turns the buzzer sound on or off for a FAIL
judgment.
Syntax
Query Syntax
SYSTem:BUZZer:FSOUND{ON|OFF}
SYSTem:BUZZer:FSOUND ?
Parameter/
Return parameter
ON
FAIL Sound on.
OFF
FAIL Sound off.
Example
SYST:BUZZ:FSOUND ON
Turns the buzzer sound on for FAIL judgments.
SYSTem:BUZZer:PTIMe
Set
Query
Description
Sets the PASS sound duration in seconds.
Syntax
Query Syntax
SYSTem:BUZZer:PTIMe <NR2>
SYSTem:BUZZer:PTIMe?
Parameter/
Return parameter
<NR2>
0.2~999.9
Example
SYST:BUZZ:PTIM 1
Sets the buzzer to 1 second for a PASS judgment.

---

## Page 125

REMOTE CONTROL
125
SYSTem:BUZZer:FTIMe
Set
Query
Description
Sets the FAIL Sound duration in seconds.
Syntax
Query Syntax
SYSTem:BUZZer:FTIMe <NR2>
SYSTem:BUZZer:FTIMe?
Parameter/
Return parameter
<NR2>
0.2~999.9
Example
SYST:BUZZ:FTIM 1
Sets the buzzer to 1 second for a FAIL judgment.
SYSTem:ERRor
Query
Description
Returns any errors in the output buffer. See the
error code table below for details.
Query Syntax
SYSTem:ERRor ?
Return parameter <string>
Returns an error string that includes
an error code and an error
description.
Error Code Table
Error code, Error description
0,No Error
20,Command Error
21,Volume Error
22,String Error
23,Query Error
24,Mode Error
25,Time Error
26,DC Over 50W (GPT-98XX), DC Over 100W (GPT-
99XX/99XXA
27,GBV > 5.4V
30,Voltage Setting Error
31,Current Setting Error
32,Current HI SET Error
33,Current LOW SET Error
34,Resistance HI SET Error

---

## Page 126

GPT-9000/9000A Series User Manual
126
35,Resistance LO SET Error
36,REF Setting Error
37,Frequency Setting Error
38,ARC Setting Error
39,RAMP Time Setting Error
40,TEST Time Setting Error
45, Buffer Error
50, Scanner Box Not Found
51, HI Channel Setting Error
52, LO Channel Setting Error
60, Get Data = 0 (GPT-9900 only gets SWEEP data)
Example
SYST:ERR ?
>0,No Error
Returns “0,No Error” as the error message.
SYSTem:GPIB:VERSion
Query
Description
Queries the GPIB version.
Query Syntax
SYSTem:GPIB:VERSion?
Return parameter <string>
Returns:
The GPIB version as a string
“GPIB,V1.00”
or
“No GPIB connected” if there is not a
GPIB device configured/connected.
Query Example
SYST:GPIB:VERS?
>GPIB,V1.00
Returns the GPIB version.

---

## Page 127

REMOTE CONTROL
127
Function Commands
FUNCtion:TEST ..................................................................................... 127
MEASure<x> ......................................................................................... 128
MAIN:FUNCtion ................................................................................... 129
FUNCtion:TEST
Set
Query
Description
Turns the currently selected test (output) on or off.
When HOLD is displayed on the screen during
AUTO tests, use the FUNCtion:TEST command to
move on to the next step.
Setting the FUNCtion:TEST command to OFF at
the end of a test will also temporarily turn the
PASS/FAIL buzzer sound off.
Syntax
Query Syntax
FUNCtion:TEST {ON|OFF}
FUNCtion:TEST?
Parameter
ON
Turns the test on.
OFF
Turns the test off.
Return parameter TEST ON
Test is on.
TEST OFF
Test is off.
Example
FUNC:TEST ON
Turns the output on.

---

## Page 128

GPT-9000/9000A Series User Manual
128
MEASure<x>
Query
Description
Returns the test parameters & results of the tester
in either MANU or AUTO mode.
MANU mode: Returns the test parameters &
results of a MANU test.
AUTO mode: Returns the test parameters & results
of the selected step (1-16) of the AUTO test.
Return parameters: function, judgment/status, test
voltage, test current/resistance, test time (time of
completed test) or ramp time (elapsed time of test
that has not been completed.
Query Syntax
MEASure<x>?
Parameter
(MANU mode)
No parameter needed for MANU
mode.
Parameter
(AUTO mode)
<x>
<NR1>1~16. Step number.
Return parameter <string>
Returns the test status of the test
in the following format:
function, judgment or status, test
voltage, test current or resistance,
test time or ramp time
Function
ACW, DCW, IR, GB
Judgment
/Status
PASS, FAIL
VIEW
Test voltage
voltage+unit
Test current
/Test resistance
current+unit
resistance+unit
Test time
/Ramp time
T=time+S
R=time+S
Example
(in MANU mode)
MEAS?
>ACW,FAIL,0.024kV,0.013 mA ,R=000.1S
Returns the test result of the current manual test.

---

## Page 129

REMOTE CONTROL
129
Example
(in MANU mode)
MEAS?
>IR,TEST,0.250kV,----Mohm,T=000.2S
Returns ---- as the test result when the reading is
invalid.
Example
(in AUTO mode)
MEAS10?
>IR,FAIL,0.250kV,999M ohm,T=010.3S
Returns step 10 of the current automatic result.
MAIN:FUNCtion
Set
Query
Description
Changes the mode between AUTO and MANU.
Syntax
Query Syntax
MAIN:FUNCtion {MANU|AUTO}
MAIN:FUNCtion ?
Parameter/
Return parameter
MANU
Puts the tester mode to MANU.
AUTO
Puts the tester mode to AUTO.
Example
MAIN:FUNC MANU
Sets the tester to MANU mode.

---

## Page 130

GPT-9000/9000A Series User Manual
130
Manual Commands
MANU:STEP ........................................................................................... 131
MANU:NAME ........................................................................................ 131
MANU:INITial ....................................................................................... 131
MANU:RTIMe ........................................................................................ 132
MANU:EDIT:MODE .............................................................................. 132
MANU:ACW:VOLTage ........................................................................ 133
MANU:ACW:CHISet ............................................................................. 134
MANU:ACW:CLOSet ............................................................................ 134
MANU:ACW:TTIMe ............................................................................. 135
MANU:ACW:FREQuency .................................................................... 136
MANU:ACW:REF .................................................................................. 136
MANU:ACW:ARCCurrent ................................................................... 137
MANU:DCW:VOLTage ........................................................................ 137
MANU:DCW:CHISet ............................................................................. 138
MANU:DCW:CLOSet ............................................................................ 138
MANU:DCW:TTIMe ............................................................................. 139
MANU:DCW:REF .................................................................................. 140
MANU:DCW:ARCCurrent ................................................................... 140
MANU:IR:VOLTage .............................................................................. 141
MANU:IR:RHISet ................................................................................... 141
MANU:IR:RLOSet .................................................................................. 142
MANU:IR:TTIMe ................................................................................... 142
MANU:IR:REF ........................................................................................ 143
MANU:GB:CURRent ............................................................................. 143
MANU:GB:RHISet ................................................................................. 144
MANU:GB:RLOSet ................................................................................ 144
MANU:GB:TTIMe .................................................................................. 144
MANU:GB:FREQuency ......................................................................... 145
MANU:GB:REF ...................................................................................... 145
MANU:GB:ZEROCHECK ..................................................................... 146
MANU:UTILity:ARCMode .................................................................. 146
MANU:UTILity:PASShold .................................................................... 147
MANU:UTILity:FAILmode .................................................................. 147
MANU:UTILity:MAXHold ................................................................... 147
MANU:UTILity:GROUNDMODE ....................................................... 148
MANU<x>:EDIT:SHOW ....................................................................... 148

---

## Page 131

REMOTE CONTROL
131
MANU:STEP
Set
Query
Description
Sets the MANU test number.
Syntax
Query Syntax
MANU:STEP <NR1>
MANU:STEP?
Parameter/
Return parameter
<NR1>
0~100.
Example
MANU:STEP 100
Sets the manual test number to 100.
MANU:NAME
Set
Query
Description
Sets or returns the test name for the selected
manual test. The test must be in MANU mode
before this command can be used.
Note only alphanumeric characters (A-Z, a-z, 0-9)
and the “_” underscore character can be used to set
the MANU test name.
Syntax
Query Syntax
MANU:NAME <string>
MANU:NAME?
Parameter/
Return parameter
<string> 10 character string. (first character must
be a letter)
Example
MANU:NAME test1
Sets the manual test name to “test1”.
MANU:INITial
Set
Description
Loads the initial (default) settings for the selected
MANU test number. The initial settings that are
loaded depend on the test function (ACW, DCW,
IR or GB).
Syntax
MANU:INITial

---

## Page 132

GPT-9000/9000A Series User Manual
132
Initial Settings
Parameter
Function
ACW
DCW
IR
GB
REF#
0.000mA
0.000mA
0000MΩ
000.0mΩ
FREQ
60Hz
X
X
60Hz
HI SET
1.000mA
1.000mA
∞MΩ
100.0mΩ
LO SET
0.000mA
0.000mA
0001MΩ
000.0mΩ
I or V
V=0.100kV V=0.100kV V=0.050kV 03.00A
TIMER
001.0S
001.0S
001.0S
001.0S
RAMP↗
000.1S
000.1S
000.1S
X
Example
MANU:INITial
Loads the initial settings for the selected MANU
number.
MANU:RTIMe
Set
Query
Description
Sets or returns the Ramp Time for the test in
seconds.
Note: A “TIME ERR” will result if the Ramp Time
+ Test Time is ≥ 240 seconds when the HI SET limit
is over 30mA (GPT-98XX) or over 80mA (GPT-
99XX/99XXA). This applies to the ACW function
only.
Syntax
Query Syntax
MANU:RTIMe <NR2>
MANU:RTIMe?
Parameter/
Return parameter
<NR2>
0.1~999.9 seconds
Example
MANU:RTIM 0.5
Sets the ramp time to half a second.
MANU:EDIT:MODE
Set
Query
Description
Sets or returns the mode (ACW, DCW, IR, GB) of
the selected manual test.
Syntax
Query Syntax
MANU:EDIT:MODE {ACW|DCW|IR|GB}
MANU:EDIT:MODE?

---

## Page 133

REMOTE CONTROL
133
Parameter/
Return parameter
ACW
AC Withstand mode
DCW
DC Withstand mode
IR
Insulation Resistance mode
GB
Ground Bond mode
Example
MANU:EDIT:MODE ACW
Sets the mode to ACW.
MANU:ACW:VOLTage
Set
Query
Description
Sets or returns the ACW voltage in kV.  The test
must first be in ACW mode before this command
can be used.
Syntax
Query Syntax
MANU:ACW:VOLTage <NR2>
MANU:ACW:VOLTage?
Parameter/
Return parameter
<NR2>
0.050 ~ 5.000 (kV)
Example
MANU:ACW:VOLT 1
Sets the ACW voltage to 1 kV.

---

## Page 134

GPT-9000/9000A Series User Manual
134
MANU:ACW:CHISet
Set
Query
Description
Sets or returns the ACW HI SET current value in
milliamps. The test must first be in ACW mode
before this command can be used.
Syntax
Query Syntax
MANU:ACW:CHISet <NR2>
MANU:ACW:CHISet?
Parameter/
Return parameter
<NR2>
0.001 ~ 042.0 (GPT-98XX)
0.001 ~ 110.0 (GPT-99XX/99XXA)
Example
MANU:ACW:CHIS 10.0
Sets the ACW HI SET current to 10 mA.
MANU:ACW:CLOSet
Set
Query
Description
Sets or returns the ACW LO SET current value in
milliamps. The LO SET value must be less than the
HI SET value.  The test must first be in ACW mode
before this command can be used.
The LO SET range must use the HI SET range. If all
the digits in the LO SET range are outside the HI
SET range, an error will be produced. All digits
outside the HI SET range are ignored and will not
be used.
For example:
HI SET value: 12.34
LO SET value1: 0.005  error
LO SET value2: 0.053  no error
In the example above LO SET value1 will produce
an error as all digits are outside the range of HI
SET. LO SET value2 will not produce an error, but
will return 0.05, not 0.053.

---

## Page 135

REMOTE CONTROL
135
Syntax
Query Syntax
MANU:ACW:CLOSet<NR2>
MANU:ACW:CLOSet?
Parameter/
Return parameter
<NR2>
0.000 ~ 041.9 (GPT-98XX)
0.000 ~ 109.9 (GPT-99XX/99XXA)
Example
MANU:ACW:CLOS 20.0
Sets the ACW LO SET current to 20 mA.
MANU:ACW:TTIMe
Set
Query
Description
Sets or returns the ACW test time in seconds. The
test must first be in ACW mode before this
command can be used.
Note: A “TIME ERR” will result if the Ramp Time
+ Test Time is ≥ 240 seconds when the HI SET limit
is over 30mA (GPT-98XX) or over 80mA (GPT-
99XX/99XXA). This applies to the ACW function
only.
In special MANU mode, the TIMER can be turned
off.
Syntax
Query Syntax
MANU:ACW:TTIMe {<NR2>|OFF}
MANU:ACW:TTIMe?
Parameter
<NR2>
OFF
0.5 ~ 999.9 seconds
TIMER OFF (special MANU mode).
Return parameter <NR2>
TIME OFF
0.5 ~ 999.9 seconds
TIMER is OFF (special MANU
mode).
Example
MANU:ACW:TTIM 1
Sets the ACW test time to 1 second.

---

## Page 136

GPT-9000/9000A Series User Manual
136
MANU:ACW:FREQuency
Set
Query
Description
Sets or returns the ACW test frequency in Hz. The
test must first be in ACW mode before this
command can be used.
Syntax
Query Syntax
MANU:ACW:FREQuency {50|60}
MANU:ACW:FREQuency?
Parameter/
Return parameter
50
50 Hz
60
60 Hz
Example
MANU:ACW:FREQ 50
Sets the ACW test frequency to 50Hz.
MANU:ACW:REF
Set
Query
Description
Sets or returns the ACW reference value in mA.
The test must first be in ACW mode before this
command can be used.
The ACW reference value must be less than the HI
SET value.
The ACW reference value must use the same range
as the HI SET value.
Syntax
Query Syntax
MANU:ACW:REF <NR2>
MANU:ACW:REF?
Parameter/
Return parameter
<NR2>
0.000 ~ 041.9 (GPT-98XX)
0.000 ~ 109.9 (GPT-99XX/99XXA)
Example
MANU:ACW:REF 0.01
Sets the ACW reference to 0.01 mA.

---

## Page 137

REMOTE CONTROL
137
MANU:ACW:ARCCurrent
Set
Query
Description
Sets or returns the ACW ARC current value in mA.
ARC must be enabled before the ARC current can
be set. The test must first be in ACW mode before
this command can be used.
ARC current uses the same range as the HI SET
value. The ARC current is limited to 2X the HI SET
value.
Syntax
Query Syntax
MANU:ACW:ARCCurrent <NR2>
MANU:ACW:ARCCurrent?
Parameter/
Return parameter
<NR2>
1.000 ~ 080.0 (GPT-98XX)
2.000 ~ 200.0 (GPT-99XX/99XXA)
Example
MANU:ACW:ARCC 0.04
Sets the ACW ARC value to 0.04 mA.
MANU:DCW:VOLTage
Set
Query
Description
Sets or returns the DCW voltage in kV. The test
must first be in DCW mode before this command
can be used.
Note: A “DC Over 50W” error will result if the
DCW Voltage X HI SET value is > 50 watts (GPT-
98XX).
Note: A “DC Over 100W” error will result if the
DCW Voltage X HI SET value is > 100 watts (GPT-
99XX/99XXA).
Syntax
Query Syntax
MANU:DCW:VOLTage <NR2>
MANU:DCW:VOLTage?
Parameter/
Return parameter
<NR2>
0.050 ~ 6.100 (kV)
Example
MANU:DCW:VOLT 6
Sets the DCW voltage to 6 kV.

---

## Page 138

GPT-9000/9000A Series User Manual
138
MANU:DCW:CHISet
Set
Query
Description
Sets or returns the DCW HI SET current value in
milliamps.  The test must first be in DCW mode
before this command can be used.
Note: A “DC Over 50W” error will result if the
DCW Voltage X HI SET value is > 50 watts.
Note: A “DC Over 100W” error will result if the
DCW Voltage X HI SET value is > 100 watts (GPT-
99XX/99XXA)
Syntax
Query Syntax
MANU:DCW:CHISet <NR2>
MANU:DCW:CHISet?
Parameter/
Return parameter
<NR2>
0.001 ~ 011.0 (GPT-98XX)
0.001 ~ 021.0 (GPT-99XX/99XXA)
Example
MANU:DCW:CHIS 5
Sets the DCW HI SET current to 5mA.
MANU:DCW:CLOSet
Set
Query
Description
Sets or returns the DCW LO SET current value in
milliamps. The LO SET value must be less than the
HI SET value.  The test must first be in DCW mode
before this command can be used.
The LO SET range must use the HI SET range. If all
the digits in the LO SET range are outside the HI
SET range, an error will be produced. All digits
outside the HI SET range are ignored and will not
be used.
For example:
HI SET value: 12.34
LO SET value1: 0.005  error
LO SET value2: 0.053  no error
In the example above LO SET value1 will produce

---

## Page 139

REMOTE CONTROL
139
an error as all digits are outside the range of HI
SET. LO SET value2 will not produce an error, but
will return 0.05, not 0.053.
Syntax
Query Syntax
MANU:DCW:CLOSet<NR2>
MANU:DCW:CLOSet?
Parameter/
Return parameter
<NR2>
0.000 ~ 010.9 (GPT-98XX)
0.000 ~ 020.9 (GPT-99XX/99XXA)
Example
MANU:DCW:CLOS 2.00
Sets the DCW LO SET current to 2mA.
MANU:DCW:TTIMe
Set
Query
Description
Sets or returns the DCW test time in seconds. The
test must first be in DCW mode before this
command can be used.
In special MANU mode, the TIMER can be turned
off.
Syntax
Query Syntax
MANU:DCW:TTIMe {<NR2>|OFF}
MANU:DCW:TTIMe?
Parameter
<NR2>
OFF
0.5 ~ 999.9 seconds
TIMER OFF (special MANU mode).
Return parameter <NR2>
TIME OFF
0.5 ~ 999.9 seconds
TIMER is OFF (special MANU mode).

---

## Page 140

GPT-9000/9000A Series User Manual
140
Example
MANU:DCW:TTIM 1
Sets the DCW test time to 1 second.
MANU:DCW:REF
Set
Query
Description
Sets or returns the DCW reference value in mA.
The test must first be in DCW mode before this
command can be used.
The reference value must be less than the HI SET
value.
The reference value uses the same range as the HI
SET value.
Syntax
Query Syntax
MANU:DCW:REF <NR2>
MANU:DCW:REF?
Parameter/
Return parameter
<NR2>
0.000 ~ 010.9 (GPT-98XX)
0.000 ~ 020.9 (GPT-99XX/99XXA)
Example
MANU:DCW:REF 0.01
Sets the DCW reference to 0.01 mA.
MANU:DCW:ARCCurrent
Set
Query
Description
Sets or returns the DCW ARC current value in mA.
ARC must be enabled to set the ARC current. The
test must first be in DCW mode before this
command can be used.
ARC current uses the same range as the HI SET
value. The ARC current is limited to 2X the HI SET
value.
Syntax
Query Syntax
MANU:DCW:ARCCurrent <NR2>
MANU:DCW:ARCCurrent?
Parameter/
Return parameter
<NR2>
1.000 ~ 20.00 (GPT-98XX)
2.000 ~ 040.0 (GPT-99XX/99XXA)

---

## Page 141

REMOTE CONTROL
141
Example
MANU:DCW:ARCC 10
Sets the DCW ARC value to 10mA.
MANU:IR:VOLTage
Set
Query
Description
Sets or returns the IR voltage in kV. The test must
first be in IR mode before this command can be
used.
Syntax
Query Syntax
MANU:IR:VOLTage <NR2>
MANU:IR:VOLTage?
Parameter/
Return parameter
<NR2>
0.05 ~ 1 (0.05kV to 1kV: steps of .05)
* GPT-99XX/99XXA also includes a
0.125kV point.
Example
MANU:IR:VOLT 1
Sets the IR voltage to 1 kV.
MANU:IR:RHISet
Set
Query
Description
Sets or returns the IR HI SET resistance value in
MΩ (GPT-98XX) or GΩ. The test must first be in IR
mode before this command can be used.
Syntax
Query Syntax
MANU:IR:RHISet <NR1>|NULL
MANU:IR:RHISet?
Parameter/
Return parameter
<NR1>
GPT-98XX only:
2 ~ 9999 (unit = MΩ)
GPT-99XX/GPT-99XXA only:
Format A: 0.002 ~ 50.00 (unit = GΩ)
Format B: 0.002G ~ 50.00G
Format C: 2M ~ 50000M
NULL
Sets the HI SET value to ∞.
Example
(GPT-98XX)
MANU:IR:RHIS 10
Sets the IR HI SET resistance to 10 MΩ.

---

## Page 142

GPT-9000/9000A Series User Manual
142
Example
(GPT-99XX/
99XXA)
MANU:IR:RHIS 0.010
Sets the IR HI SET resistance to 10 MΩ.
MANU:IR:RLOSet
Set
Query
Description
Sets or returns the IR LO SET resistance value in
MΩ (GPT-98XX) or GΩ. The LO SET value must be
less than the HI SET value.  The test must first be
in IR mode before this command can be used.
Syntax
Query Syntax
MANU:IR:RLOSet<NR1>
MANU:IR:RLOSet?
Parameter/
Return parameter
<NR1>
GPT-98XX only:
1 ~ 9999 (unit = MΩ)
GPT-99XX/GPT-99XXA only:
Format A: 0.001 ~ 50.00 (unit = GΩ)
Format B: 0.001G ~ 50.00G
Format C: 1M ~ 50000M
Example
(GPT-98XX)
MANU:IR:RLOS 10
Sets the IR LO SET resistance to 10MΩ.
Example
(GPT-99XX/
99XXA)
MANU:IR:RLOS 0.010
Sets the IR LO SET resistance to 10MΩ.
MANU:IR:TTIMe
Set
Query
Description
Sets or returns the IR test time in seconds. The test
must first be in IR mode before this command can
be used.
Syntax
Query Syntax
MANU:IR:TTIMe <NR2>
MANU:IR:TTIMe?
Parameter/
Return parameter
<NR2>
1.0 ~ 999.9  seconds
Example
MANU:IR:TTIM 1
Sets the IR test time to 1 second.

---

## Page 143

REMOTE CONTROL
143
MANU:IR:REF
Set
Query
Description
Sets or returns the IR reference value in MΩ (GPT-
98XX) or GΩ. The test must first be in IR mode
before this command can be used.
The reference value must be lower than the HI SET
value.
Syntax
Query Syntax
MANU:IR:REF <NR1>
MANU:IR:REF?
Parameter/
Return parameter
<NR1>
GPT-98XX only:
0000 ~ 9999 (unit = MΩ)
GPT-99XX/GPT-99XXA only:
Format A: 0 ~ 50.00 (unit = GΩ)
Format B: 0G ~ 50.00G
Format C: 0M ~ 50000M
Example
(GPT-98XX)
MANU:IR:REF 900
Sets the IR reference to 900 MΩ.
Example
(GPT-99XX/
99XXA)
MANU:IR:REF 0.900
Sets the IR reference to 900 MΩ.
MANU:GB:CURRent
Set
Query
Description
Sets or returns the GB current in A. The test must
first be in GB mode before this command can be
used.
Syntax
Query Syntax
MANU:GB:CURRent <NR2>
MANU:GB:CURRent?
Parameter/
Return parameter
<NR2>
3.00~33.00 (GPT-98XX)
3.00~33.00 (GPT-99XX)
Example
MANU:GB:CURR 3.00
Sets the GB current to 3.00A.

---

## Page 144

GPT-9000/9000A Series User Manual
144
MANU:GB:RHISet
Set
Query
Description
Sets or returns the GB HI SET resistance value in
mΩ. The test must first be in GB mode before this
command can be used.
Syntax
Query Syntax
MANU:GB:RHISet <NR2>
MANU:GB:RHISet?
Parameter/
Return parameter
<NR2>
000.1 ~ 650.0
Example
MANU:GB:RHIS 100.0
Sets the HI SET value to 100mΩ.
Note
If the (GB current x HI SET resistance) > 5.4V, then an
error will be generated (“GBV > 5.4V”).
MANU:GB:RLOSet
Set
Query
Description
Sets or returns the GB LO SET resistance value in
mΩ. The LO SET value must be less than the HI
SET value.  The test must first be in GB mode
before this command can be used.
Syntax
Query Syntax
MANU:GB:RLOSet<NR2>
MANU:IR:RLOSet?
Parameter/
Return parameter
<NR2>
0.000 ~ 649.9
Example
MANU:GB:RLOS 50
Sets the GB LO SET resistance to 50mΩ.
MANU:GB:TTIMe
Set
Query
Description
Sets or returns the GB test time in seconds. The test
must first be in GB mode before this command can
be used.

---

## Page 145

REMOTE CONTROL
145
Syntax
Query Syntax
MANU:GB:TTIMe <NR2>
MANU:GB:TTIMe?
Parameter/
Return parameter
<NR2>
0.5 ~ 999.9  seconds
Example
MANU:GB:TTIM 1
Sets the GB test time to 1 second.
MANU:GB:FREQuency
Set
Query
Description
Sets or returns the GB test frequency in Hz. The
test must first be in GB mode before this command
can be used.
Syntax
Query Syntax
MANU:GB:FREQuency {50|60}
MANU:GB:FREQuency?
Parameter/
Return parameter
50
50 Hz
60
60 Hz
Example
MANU:GB:FREQ 50
Sets the GB test frequency to 50Hz.
MANU:GB:REF
Set
Query
Description
Sets or returns the GB reference value in mΩ. The
test must first be in GB mode before this command
can be used.
Syntax
Query Syntax
MANU:GB:REF <NR2>
MANU:GB:REF?
Parameter/
Return parameter
<NR2>
0.000 ~ 649.9
Example
MANU:GB:REF 100
Sets the GB reference to 100 mΩ.

---

## Page 146

GPT-9000/9000A Series User Manual
146
MANU:GB:ZEROCHECK
Set
Query
Description
Performs the zero check function.  The test must
first be in GB mode and in the Ready Status before
this command can be used.
See page 73 for details on the ZERO function.
Syntax
Query Syntax
MANU:GB:ZEROCHECK {ON|OFF}
MANU:GB:ZEROCHECK?
Parameter/
Return parameter
ON
Zero function is active.
OFF
Zero function is not active.
Example
MANU:GB:ZEROCHECK OFF
Activates the ZERO function.
MANU:UTILity:ARCMode
Set
Query
Description
Sets or returns the ARC mode status for the
current test.
The ARC mode cannot be set for the IR and GB
function.
Syntax
Query Syntax
MANU:UTILity:ARCMode {OFF|ON_CONT|
ON_STOP}
MANU:UTILity:ARCMode?
Parameter/
Return parameter
OFF
Turns ARC mode off.
ON_CONT Sets ARC mode to ON and
CONTINUE.
ON_STOP Sets ARC mode to ON and STOP.
Example
MANU:UTIL:ARCM OFF
Turns ARC mode OFF.

---

## Page 147

REMOTE CONTROL
147
MANU:UTILity:PASShold
Set
Query
Description
Sets or returns the PASS HOLD setting for the
current test.
Syntax
Query Syntax
MANU:UTILity:PASShold {ON|OFF}
MANU:UTILity:PASShold?
Parameter/
Return parameter
OFF
Turns PASS HOLD off.
ON
Turns PASS HOLD on.
Example
MANU:UTIL:PASS OFF
Turns PASS HOLD OFF.
MANU:UTILity:FAILmode
Set
Query
Description
Sets or returns the FAIL mode setting for the
current test.
Syntax
Query Syntax
MANU:UTILity:FAILmode {CONT|HOLD|STOP}
MANU:UTILity:FAILmode?
Parameter/
Return parameter
CONT
Sets/returns the fail mode as continue.
HOLD
Sets/returns the fail mode as hold.
STOP
Sets/returns the fail mode as stop.
Example
MANU:UTIL:FAIL CONT
Sets the fail mode to CONT (continue).
MANU:UTILity:MAXHold
Set
Query
Description
Sets or returns the MAX HOLD setting for the
current test.
Syntax
Query Syntax
MANU:UTILity:MAXHold {ON|OFF}
MANU:UTILity:MAXHold?
Parameter/
Return parameter
OFF
Turns MAX HOLD off.
ON
Turns MAX HOLD on.

---

## Page 148

GPT-9000/9000A Series User Manual
148
Example
MANU:UTIL:MAXH ON
Turns MAX HOLD on.
MANU:UTILity:GROUNDMODE
Set
Query
Description
Sets or returns the Grounding mode of the current
test.
The Ground Mode setting cannot be turned on
with the IR and GB function.
Syntax
Query Syntax
MANU:UTILity:GROUNDMODE {ON|OFF}
MANU:UTILity:GROUNDMODE?
Parameter/
Return parameter
OFF
Turns ground mode off.
ON
Turns ground mode on.
Example
MANU:UTIL:GROUNDMODE ON
Turns GROUND MODE on.
MANU<x>:EDIT:SHOW
Query
Description
Returns the test parameters of a manual test.
Query Syntax
MANU<x>:EDIT:SHOW?
Parameter/
Return parameter
<x>
<NR1> 000~100. Manual test number
<string>
Returns a string in the following
format:
Test function, test voltage, HI SET
value, LO SET value, Ramp time, test
time.
Example
MANU1:EDIT:SHOW ?
> ACW,0.100kV,H=01.00mA,L=00.00mA,R=000.1S,
>T=001.0S.
Returns the test parameters of manual test number 1.

---

## Page 149

REMOTE CONTROL
149
Sweep Commands
SWEEP:DATA:STATus ........................................................................ 149
SWEEP<X>:DATA:SHOW ................................................................... 150
SWEEP:GRAPh:SHOW ........................................................................ 151
SWEEP :GRAPh:LINE .......................................................................... 151
SWEEP:STARt:TIME ............................................................................. 152
SWEEP:DATA:STATus
Query
Description
Returns the sweep mode, the voltage and current
settings and the number data points that are used
in the last sweep. There can be a maximum of 190
data points, depending on the testing time.
The data is returned as a string in the following
format:
SWEEP MODE,VSET,ISET,Get Data[#data points].
Query Syntax
SWEEP:DATA:STATus?
Return parameter <string> SWEEP MODE, VSET+unit, ISET+units,
Get Data=number of data points
Example
SWEEP:DATA:STATus?
>ACW,V=0.108kV,HI=10.96 mA  ,Get Data=011

---

## Page 150

GPT-9000/9000A Series User Manual
150
SWEEP<X>:DATA:SHOW
Query
Description
Returns the data associated with a sweep graph.
Data can be returned in one of two ways; either all
the data can be returned or only the data at a
particular point in time.
The test points are evenly distributed. There can be
up to 190 data points.
If only the data from a single point is returned then
the data is returned in the following format*:
DATA POINT, VSET, ISET, TIME, CR+LF
If the all the data for the all the points is returned
then the data is returned in the following format*:
ACW MODE,CR+LF
No.,V(kV),I(mA), T(S) ,CR+LF
001,0.071,0.032,0000.1,CR+LF
002,0.111,0.047,0000.2,CR+LF
…………………………………
013,0.601,0.215,0001.3,CR+LF
END
* Where CR+LF is a carriage return and line feed
code. Time is in seconds.
Query Syntax
SWEEP<X>:DATA:SHOW?
Parameter
<X>
<NR1> 1~190 (single data point)
<X>
<NR1> 0 (all data points)
Single Data Point
Example
SWEEP10:DATA:SHOW?
> 010,0.106,00.00,0001.0, CR+LF
Returns the data at point 10, which is at the 1 second
time for the sweep test.

---

## Page 151

REMOTE CONTROL
151
All Data Points
Example
SWEEP0:DATA:SHOW?
>ACW MODE,CR+LF
>No.,V(kV),I(mA), T(S) ,CR+LF
>001,0.071,0.032,0000.1,CR+LF
>002,0.111,0.047,0000.2,CR+LF
>…………………………………
>013,0.601,0.215,0001.3,CR+LF
>END
This will return all the data from the sweep graph.
SWEEP:GRAPh:SHOW
Set
Query
Description
Turns the sweep graph on or off on the GPT-
99XX/99XXA display.
Syntax
Query Syntax
SWEEP:GRAPh:SHOW {ON|OFF}
SWEEP:GRAPh:SHOW?
Parameter/
Return parameter
ON
Turn the sweep graph on.
OFF
Turn the sweep graph off.
Example
SWEEP:GRAP:SHOW ON
Displays the sweep graph on the LCD display.
SWEEP :GRAPh:LINE
Set
Query
Description
Sets or returns which lines are shown on the sweep
graph.
Syntax
Query Syntax
SWEEP:GRAPh:LINE <NR1>
SWEEP:GRAPh:LINE?

---

## Page 152

GPT-9000/9000A Series User Manual
152
Parameter/
Return parameter
<NR1>
Description
0
Turn all lines off/all lines are off.
1
Displays the graph line for the primary
test item. See page 77 for details.
For example: V for ACW, DCW and IR
tests, I for GB tests.
2
Displays the graph line for the secondary
test items.
For example: I for ACW and DCW tests,
R for IR and GB tests.
3
Turn all lines on/all lines are on.
Example
SWEEP:GRAP:LINE 3
Turns all the graph lines on.
SWEEP:STARt:TIME
Set
Query
Description
Sets or returns the start time (STA.t) of the sweep
graph in milliseconds.
This setting will also set what the time will be for
the first point for the sweep data that is returned in
the SWEEP:DATA:SHOW query.
Syntax
Query Syntax
SWEEP:STARt:TIME <NR2>
SWEEP:STARt:TIME ?
Parameter/
Return parameter
<NR2>
0.1~1999.8 seconds
Example
SWEEP:STARt:TIME 1000.0
Sets the sweep start time to 1000 seconds.

---

## Page 153

REMOTE CONTROL
153
Auto Commands
AUTO:STEP ........................................................................................... 153
AUTO<x>:PAGE:SHOW ...................................................................... 154
AUTO:PAGE:MOVE ............................................................................. 154
AUTO:PAGE:SWAP ............................................................................. 155
AUTO:PAGE:SKIP ................................................................................ 155
AUTO:PAGE:DEL ................................................................................. 156
AUTO:NAME ........................................................................................ 156
AUTO:EDIT:ADD ................................................................................. 157
TESTok:RETurn ..................................................................................... 157
* SRE ......................................................................................................... 158
AUTO:STEP
Set
Query
Description
Sets or queries the AUTO number (automatic test
number).
Syntax
Query Syntax
AUTO:STEP <NR1>
AUTO:STEP?
Parameter/
Return parameter
<NR1>
1~100.
Example
AUTO:STEP 100
Sets the current AUTO number to 100.

---

## Page 154

GPT-9000/9000A Series User Manual
154
AUTO<x>:PAGE:SHOW
Query
Description
Returns the Page View of the selected automatic
test in the following format:
step1:MANU number, step2: MANU number,
step3….etc.
Query Syntax
AUTO<x>:PAGE:SHOW?
Parameter/
<x>
<NR1> 1~100
Example
AUTO1:PAGE:SHOW?
>01:011  ,02:004   ,03:003  ,04:014   ,
>05:015  ,06:020* ,07:012  ,08:018   ,
>09:        ,10:         ,11:        ,12:         ,
>13:        ,14:         ,15:        ,16:         ,
Shows the Page View for AUTO number 1.
AUTO:PAGE:MOVE
Set
Description
Moves the source step to the desired destination.
Syntax
AUTO:PAGE:MOVE <Value1>,<Value2>
Parameter/
<Value1> <NR1> 1~16 (source step)
<Value2> <NR1> 1~16 (destination step)
Example
AUTO:PAGE:MOVE 1, 4
Moves the contents of step 1 to the step 4.
A CW = 0 .
0 0 k
1
O V E
M
WA P
S
K I P
S
D E L
E
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 0 1
M A N U _ N
M E
A
V
H
# 0 1 : 0 1 0
# 0 2 : 0 0 1
# 0 3 : 0 0 3
# 0 4 : 0 0 4
# 0 5 : 0 0 7
# 0 6 : 0 0 3
# 0 7 : 0 3 8
# 0 8 : 0 0 5
# 0 9 :
# 1 0 :
# 1 1 :
# 1 2 :
# 1 3 :
# 1 4 :
# 1 5 :
# 1 6 :
1 . 0 0 m A
E
S
= 0
T
_
I

---

## Page 155

REMOTE CONTROL
155
AUTO:PAGE:SWAP
Set
Description
Swaps the source step with destination step.
Syntax
AUTO:PAGE:SWAP <Value1>,<Value2>
Parameter/
<Vaue1> <NR1> 1~16 (source step)
<Value2> <NR1> 1~16 (destination step)
Example
AUTO:PAGE:SWAP 1, 4
Swaps the contents of step 1 with step 4.
A CW = 0 .
0 0 k
1
O V E
M
WA P
S
K I P
S
D E L
E
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 0 1
M A N U _ N
M E
A
V
H
# 0 1 : 0 1 0
# 0 2 : 0 0 1
# 0 3 : 0 0 3
# 0 4 : 0 0 4
# 0 5 : 0 0 7
# 0 6 : 0 0 3
# 0 7 : 0 3 8
# 0 8 : 0 0 5
# 0 9 :
# 1 0 :
# 1 1 :
# 1 2 :
# 1 3 :
# 1 4 :
# 1 5 :
# 1 6 :
1 . 0 0 m A
E
S
= 0
T
_
I
AUTO:PAGE:SKIP
Set
Description
Skips the selected step when an AUTO test is run.
This is shown as an asterisk (*) when in the PAGE
view.
Syntax
AUTO:PAGE:SKIP <NR1>,{ON|OFF}
Parameter/
<NR1>
1~16 (step no.#)
ON
Skip the selected step.
OFF
Un-skip the selected step.
Example
AUTO:PAGE:SKIP 1,ON
Skips step number #1.
A CW = 0 .
0 0 k
1
O V E
M
WA P
S
K I P
S
D E L
E
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 0 1
M A N U _ N
M E
A
V
H
# 0 1 : 0 1 0
# 0 2 : 0 0 1
# 0 3 : 0 0 3
# 0 4 : 0 0 4
# 0 5 : 0 0 7
# 0 6 : 0 0 3
# 0 7 : 0 3 8
# 0 8 : 0 0 5
# 0 9 :
# 1 0 :
# 1 1 :
# 1 2 :
# 1 3 :
# 1 4 :
# 1 5 :
# 1 6 :
1 . 0 0 m A
E
S
= 0
T
_
I
*

---

## Page 156

GPT-9000/9000A Series User Manual
156
AUTO:PAGE:DEL
Set
Description
Deletes the selected step from the AUTO test. The
remaining steps move up to replace the deleted
step.
Syntax
AUTO:PAGE:DEL <NR1>
Parameter/
<NR1>
1~16 (step no.#)
Example
AUTO:PAGE:DEL 3
Deletes the contents of step number #3.
A CW = 0 .
0 0 k
1
O V E
M
WA P
S
K I P
S
D E L
E
M
A U
O
T
N A
_
0
A U T O = 0 0 1 - 0 1
M A N U _ N
M E
A
V
H
# 0 1 : 0 1 0
# 0 2 : 0 0 1
# 0 3 : 0 0 3
# 0 4 : 0 0 4
# 0 5 : 0 0 7
# 0 6 : 0 0 3
# 0 7 : 0 3 8
# 0 8 : 0 0 5
# 0 9 :
# 1 0 :
# 1 1 :
# 1 2 :
# 1 3 :
# 1 4 :
# 1 5 :
# 1 6 :
1 . 0 0 m A
E
S
= 0
T
_
I
AUTO:NAME
Set
Query
Description
Sets or returns the AUTO name for the selected
automatic test. The test must be in AUTO mode
before this command can be used.
Note only alphanumeric characters (A-Z, a-z, 0-9)
and the “_” underscore character can be used to set
the AUTO test name.
Syntax
Query Syntax
AUTO:NAME <string>
AUTO:NAME?
Parameter/
Return parameter
<string> 10 character string. (first character must
be a letter)
Example
AUTO:NAME program1
Sets the AUTO name to “program1”.

---

## Page 157

REMOTE CONTROL
157
AUTO:EDIT:ADD
Set
Description
Add the selected MANU test to the current AUTO
number.
Syntax
AUTO:EDIT:ADD <NR1>
Parameter/
<NR1>
1~100
Example
AUTO:EDIT:ADD 7
Adds MANU-007 to the current AUTO number.  I.e.,
A CW = 0 .
0 0 k
1
O V E
M
WA P
S
K I P
S
D E L
E
M
A U
O
T
N A
_
7
A U T O = 0 0 5 - 0 0
M A N U _ N
M E
A
V
H
# 0 1 : 0 1 0
# 0 2 : 0 0 1
# 0 3 : 0 0 3
# 0 4 : 0 0 4
# 0 5 : 0 0 7
# 0 6 :
# 0 7 :
# 0 8 :
# 0 9 :
# 1 0 :
# 1 1 :
# 1 2 :
# 1 3 :
# 1 4 :
# 1 5 :
# 1 6 :
MANU test added to
last step
1 . 0 0 m A
E
S
= 0
T
_
I
TESTok:RETurn
Set
Query
Description
Allows “OK” to be displayed on the remote
terminal when a test has stopped (PASS/FAIL or
STOP).  This applies for MANU and AUTO mode.
By default, TESTok:RETurn is set to OFF.
Syntax
Query Syntax
TESTok:RETurn {ON|OFF}
TESTok:RETurn?
Parameter/
Return parameter
ON
Enables the “OK” message to be
displayed.
OFF
Disables the message
Example
TEST:RET OFF
Disables the message.

---

## Page 158

GPT-9000/9000A Series User Manual
158
* SRE
Query
Description
AUTO MODE only. Use this command to get
measurement step number at the current point in
time during AUTO MODE testing.
Example: User send command “*SRE” to GPT-9000
during AUTO mode
Query Syntax
* SRE?
Return parameter <NR1>
00~16
Example
* SRE?
>5
The current test step is number 5. This indicates that
steps 1~4 have already been completed and the
results for those steps can now be retrieved.

---

## Page 159

REMOTE CONTROL
159
Common Commands
* CLS ......................................................................................................... 159
* IDN ........................................................................................................ 159
* CLS
Set
Description
The *CLS command clears the internal registers.
Syntax
* CLS
* IDN
Query
Description
Queries the model number, serial number, and
firmware version of the tester.
Query Syntax
* IDN?
Return parameter <string> Returns the instrument identification as a
string in the following format:
GPT-9803, XXXXXXXXXXXX, V1.00
Model number : GPT-9803
Serial number :12 character serial number
Firmware version : V1.00

---

## Page 160

GPT-9000/9000A Series User Manual
160
Remote Commands
* RMTOFF ................................................................................................ 160
* RMTOFF
Set
Description
This command can be used to terminate a remote
session. When this command is used “RMT” will
no longer be displayed on the front panel,
indicating that remote mode has been terminated.
Syntax
* RMTOFF
Special Functions
Inter Lock Key Open .............................................................................. 160
Inter Lock Key Open
Set
Description
This special function is not a command. When in
remote mode, the GPT-9000 will send the message,
“Inter Lock Key Open” if a test is started with
INTERLOCK set to ON, but the interlock signal
I/O pins are not shorted (either with the included
interlock key or manually).
This special function is analogous to the
“INTERLOCK OPEN”message that is displayed on
the front panel under the same conditions (page
104).

---

## Page 161

REMOTE CONTROL
161
Error Messages
Background
The possible error messages returned from
SYST:ERR? query are listed below.
Error
Error Code
Command Error
0x14
Value Setting Error
0x15
String Setting Error
0x16
Query Error
0x17
MODE Setting Error
0x18
Time Error
0x19
DC Over 50W (GPT-98XX only)
0x1A
DC Over 100W
(GPT-99XX/99XXA only)
0x1A
GBV > 5.4V
0x1B

---

## Page 162

GPT-9000/9000A Series User Manual
162
FAQ
* The tester will not turn on.
* The panel keys are not working.
* When I press the START button the tester will not start testing?
* The accuracy does not match the specification.
The tester will not turn on.
Ensure the power cord is connected. Ensure the line input is set to
the correct line voltage. Check to make sure the fuse is not blown.
See page 164.
The panel keys are not working.
Ensure the tester is not in remote mode, page 116.
Ensure the tester is not in SIGNAL I/O or Remote Connect mode,
page 102.
When I press the START button the tester will not start
testing?
The tester must first be in the READY status before a test can be
started. Ensure the tester displays READY before pressing the
START button, page 64 (manual test), 90(automatic test).
If “Double Action” is enabled, the START button must be pressed
0.5 seconds after the STOP button is pressed, otherwise the tester
will not start testing.

---

## Page 163

FAQ
163
If “Interlock” is enabled, the interlock key must be inserted into the
signal I/O port on the rear before a test can be started. See page 110
for details.
Lastly, ensure that the Start Ctrl setting is correctly configured in
the Common Utility menu. For example, to enable the START
button to start a test, ensure that the Start Ctrl setting is set to
FRONT PANEL. See page 102 for details.
The accuracy does not match the specification.
Make sure the tester is powered on for at least 30 minutes, within
+15°C~+35°C. This is necessary to stabilize the unit to match the
specification.
For more information, contact your local dealer or GWInstek at
www.gwinstek.com / marketing@goodwill.com.tw.

---

## Page 164

GPT-9000/9000A Series User Manual
164
APPENDIX
Fuse Replacement
Steps
1. Turn the instrument
off.
POWER
2. Remove the power
cord.
220
100
120
230
3. Remove the fuse
socket using a flat
screwdriver.
220
100
120
230
4. Replace the fuse in
the fuse holder.
220
100
120
230
5. Ensure the correct line voltage is lined up with
the arrow on the fuse holder. Insert the fuse
socket.

---

## Page 165

APPENDIX
165
220
100
120
230
220
100
120
230
Rating
The fuse for the GPT-98XX and the GPT-
99XX/99XXA have different ratings:
GPT-98XX:
100V/120V
T5A 250V
220V/230V
T2.5A 250V
GPT-99XX/99XXA:
100V/120V
T10A 250V
220V/230V
T6.3A 250V
Test Errors
The following error messages or messages may appear on the GPT
screen when configuring or running tests.
Error Messages
Description
TIME ERR
For ACW tests.
GPT-98XX:
TIME ERR is displayed when HI SET ≥
30.00mA~40.00mA and if the RAMP
time
and the TEST TIME setting is > 240 seconds.
GPT-99XX/99XXA:
TIME ERR is displayed when HI SET ≥
80.00mA~100.0mA and if the RAMP
time
and the TEST TIME setting is > 240 seconds.
OVER 50W (GPT-98XX) For DCW tests. OVER 50W is displayed if the
HI SET setting multiplied by the Voltage setting
is greater than 50W (GPT-98XX only).
OVER 100W
(GPT-99XX/99XXA)
For DCW tests. OVER 100W is displayed if the
HI SET setting multiplied by the Voltage setting
is greater than 100W (GPT-99XX/99XXA only).

---

## Page 166

GPT-9000/9000A Series User Manual
166
I ERR
For ACW, DCW tests. Shown when the current
is set too high.
SHORT
Voltage is too low or there is no High Voltage
output. Indicates that the DUT could be
shorted.
V ERR
For ACW, DCW tests. Indicates that an
abnormal voltage has been detected.
V = 0
For GB tests. Voltage is equal to 0. Check to
see that the SENSE H or SOURCE H is not
open.
R ERR
For IR tests. The voltage is too high or
resistance=0Ω. Check to see whether the DUT
or test lead is shorting.
For GB tests. The resistance is too high.
I<SET
For GB tests. Current too low. Indicates that
the SOURCE L or SOURCE H test lead is open
or poorly connected. Test the test lead
connection with the DUT to confirm.
I>SET
For GB tests. Current is too high.
R=0
For GB tests. Resistance = 0. This error
indicates that there is an error with the
measured resistance (0Ω). Perform the zeroing
function again.
GBV OVER
GBV > 5.4V

---

## Page 167

APPENDIX
167
GPT-9000/9000A Specifications
The specifications apply when the GPT-9000/9000A is powered on
for at least 30 minutes at 15˚C~35˚C.
Specifications
Environment
Range
Temperature
Humidity
Warranty
15˚C ~ 35˚C
≤70% (No
condensation)
Operation
0˚C ~ 40˚C
≤70% (No
condensation)
Storage
* 10˚C ~ 70˚C
≤85% (No
condensation)
Installation Location
Indoors at an amplitude of up to 2000m.
AC Withstanding Voltage
Output Voltage Range
0.050kV~ 5.000kV1
Output Voltage Resolution
2V
Output Voltage Accuracy
 (1% of setting +5V) with no load
Maximum Rated Load(Table1) 200 VA (5kV/40mA) [GPT-98XX]
500 VA (5kV/100mA) [GPT-99XX/99XXA]
Maximum Rated Current
40mA [GPT-98XX], 100mA [GPT-99XX/99XXA]
0.001mA ~ 10mA(0.1kV≤V≤0.5kV)
0.001mA ~ 40mA(0.5kV<V≤5kV) [GPT-98XX]
0.001mA ~ 100mA(0.5kV<V≤5kV) [GPT-99XX/
99XXA]
Output Voltage Waveform
Sine wave
Frequency
50 Hz / 60 Hz
Voltage Regulation
 1% +5V
[Maximum rated load → no load]
Voltmeter Accuracy
 (1% of reading+ 5V)
Current Measurement Range
0.001mA~040.0mA [GPT-98XX]
0.001mA~100.0mA [GPT-99XX/GPT-99XXA]
Continued…

---

## Page 168

GPT-9000/9000A Series User Manual
168
Current Best Resolution
GPT-98XX:
1uA
0.001mA(0.001mA~0.999mA)
0.01mA(01.00mA~09.99mA)
0.1mA(010.0~040.0mA)
GPT-99XX/GPT-99XXA:
1uA
0.001mA(0.001mA~1.100mA)
0.01mA(01.11mA~11.00mA)
0.1mA(011.1~100.0mA)
Current Measurement
Accuracy
GPT-98XX:
± (1.5% of rdg + 30 counts) when HI SET<1.00mA
± (1.5% of rdg + 3 counts) when HI SET≥1.00mA
GPT-99XX/GPT-99XXA:
± (1.5% of rdg + 30 counts) when HI SET<1.11mA
± (1.5% of rdg + 3 counts) when HI SET≥1.11mA
Judgment Valid Range (ACW) HI SET:
0.011mA to 1.100mA
00.11mA to 11.00mA
001.1mA to 040.0mA(GPT-99xx/99xxA is 100.0mA)
LOW SET:
0.010mA to 1.099mA
00.10mA to 10.99mA
001.0mA to 039.9mA(GPT-99xx/99xxA is 099.9mA)
Window Comparator Method Yes
ARC DETECT
Yes
Rise-time Control Function
Yes
RAMP (Ramp Time)
0.1~999.9S
TIMER (Test Time)
OFF2, 0.5S~999.9S
GND
ON/OFF
1 At least 0.5 seconds is needed to reach a set voltage of 50V/10mA.
2 The timer can only be turned off under special MANU mode (MANU=***-000).

---

## Page 169

APPENDIX
169
DC Withstanding Voltage
Output Voltage Range
0.050kV ~ 6.000kV1
Output Voltage Resolution
2V
Output Voltage Accuracy
 (1% of setting +5V) with no load
Maximum Rated Load(Table1) 50W (5kV/10mA)[GPT-98XX]
100W (5kV/20mA)[GPT-99XX/99XXA]
Maximum Rated Current
10mA [GPT-98XX, 20mA [GPT-99XX/99XXA]
0.001mA ~ 2mA (0.1kV≤V≤0.5kV)
0.001mA ~ 10mA (0.5kV<V≤6kV)[GPT-98XX]
0.001mA ~ 20mA (0.5kV<V≤6kV)[GPT-99XX/
99XXA]
Voltmeter Accuracy
 (1% of reading+ 5V)
Voltage Regulation
 1% +5V
[Maximum rated load → no load]
Current Measurement Range
0.001mA~010.0mA [GPT-98XX]
0.001mA~020.0mA [GPT-99XX/99XXA]
Current Best Resolution
GPT-98XX:
1uA
0.001mA(0.001mA~0.999mA)
0.01mA(01.00mA~09.99mA)
0.1mA(010.0mA)
GPT-99XX/99XXA:
1uA
0.001mA(0.001mA~1.100mA)
0.01mA(01.11mA~11.00mA)
0.1mA(011.0mA~020.0mA)
Current Measurement
Accuracy
GPT-98XX:
± (1.5% of rdg + 30 counts) when HI SET <1.00mA
(1.5% of rdg + 3 counts) when HI SET ≥1.00mA
GPT-99XX/99XXA:
± (1.5% of rdg + 30 counts) when HI SET <1.11mA
(1.5% of rdg + 3 counts) when HI SET ≥1.11mA
Judgment Valid Range (DCW) HI SET:
0.011mA to 1.100mA
00.11mA to 10.00mA(GPT-99xx/99xxA 11.00mA)
001.1mA to 020.0mA(GPT-99xx/99xxA only)
LOW SET:
0.010mA to 1.099mA
00.10mA to 09.99mA(GPT-99xx/99xxA 10.99mA)
001.0mA to 019.9mA(GPT-99xx/99xxA only)
Window Comparator Method Yes
Continued…

---

## Page 170

GPT-9000/9000A Series User Manual
170
ARC DETECT
Yes
Rise-time Control Function
Yes
RAMP (Ramp Time)
0.1~999.9S
TIMER (Test Time)
OFF2, 0.5S~999.9S
GND
ON/OFF
1 At least 0 .5 seconds is needed to reach a set voltage of 50V/2mA.
2 The timer can only be turned off under special MANU mode (MANU=***-000).
Insulation Resistance Test
Output Voltage
50V~1000V *GPT-99XX/99XXA also includes a
125V test point.
Output Voltage Resolution
50V
Output Voltage Accuracy
(1% of setting+5V) with no load
Resistance Measurement
Range
1M~ 9500M (GPT-98XX)
1M~ 50G (GPT-99XX/99XXA)
Test Voltage
Measurement Range Accuracy
(GPT-98XX)
50V≤V≤450V
1~50MΩ
±(5% of reading +1 count)
51~2000MΩ
±(10% of reading +1 count)
500V≤V≤1000V 1~500MΩ
±(5% of reading +1 count)
501~9500MΩ
±(10% of reading +1 count)
(GPT-99XX/ 99XXA)
50V≤V≤450V
0.001~0.050GΩ
±(5% of reading +1 count)
0.051~2.000GΩ
±(10% of reading +1 count)
500V≤V≤1000V 0.001~0.500GΩ
±(5% of reading +1 count)
0.501~9.999GΩ
±(10% of reading +1 count)
10.00~50.00GΩ
±(20% of reading +1 count)
Output Impedance
600kΩ
Window Comparator Method Yes
Rise-time Control Function
Yes
RAMP (Ramp Time)
0.1~999.9S
TIMER (Test Time)
1S~999.9S
GND
OFF

---

## Page 171

APPENDIX
171
Ground Bond Test
Output Current Range
03.00A~30.00A (GPT-98XX)
03.00A~32.00A (GPT-99XX)
Output Current Accuracy
 (1% of setting +0.2A) when 3A≤I≤8A
 (1% of setting +0.05A) when 8A<I≤30A
(GPT-98XX)
 (1% of setting +0.05A) when 8A<I≤32A
(GPT-99XX)
Output Current Resolution
0.01A
Frequency
50Hz/60Hz selectable
Ohmmeter Measurement
Accuracy
 (1% of reading +2m)
Ohmmeter Measurement
Range
10m~650.0m (depending on output current)
GPT-98XX:
GPT-99XX:
Test Voltage
Max. 6V(AC)open-circuit
Ohmmeter Measurement
Resolution
0.1m
Continued…

---

## Page 172

GPT-9000/9000A Series User Manual
172
Windows Comparator Method Yes
TIMER (Test Time)
0.5S~999.9S
GND
OFF
Interface
REMOTE (Remote terminal)
Yes
SIGNAL IO
Yes
RS232
Yes
USB (Device)
Yes
GPIB
Yes (OPTION)
General
DISPLAY
240 x 64 dot matrix LED back light LCD
MEMORY
AUTO/MANU mode 100 memory blocks total
POWER SOURCE
AC100V/120V/220V/230V 10%
50Hz/60Hz
ACCESSORIES
Power cord x1, Quick Start Guide x1
User Manual x1 (CD)
GHT-114x1 for GPT-9801/9802/9803/9901A/
9902A/9903/9903A
GHT-114x1, GTL-115x1 for GTP-9804/9904
DIMENSIONS & WEIGHT
GPT-98XX: Approx. 330(W) x 148(H) x 452(D) mm
(Max.), 19kg(Max)
GPT-99XX: Approx. 330(W) x 148(H) x 587(D) mm
(Max.), 27kg(Max)
GPT-99XXA: Approx. 330(W) x 148(H)
x 482(D) mm(Max), 24kg(Max)
Table 1a: Output Limitation in Withstanding Voltage Testing (GPT-98XX)
Upper Current
Pause
Output Time
AC
30mA≤I≤40mA  At least as long
as the output
time
Maximum 240
seconds
0.001mA≤I<30
mA
Not necessary
Continuous
output possible
DC
0.001mA≤I≤10
mA
Not necessary
Continuous
output possible
GB
15A<I≤30A
At least as long
as the output
time
999.9
3A≤I≤15A
Not necessary
999.9
NOTE: Output Time = Ramp Time + Test Time.

---

## Page 173

APPENDIX
173
Table 1b: Output Limitation in Withstanding Voltage Testing (GPT-99XX/99XXA)
Upper Current
Pause
Output Time
AC
80mA≤I≤100mA  At least as long
as the output
time
Maximum 240
seconds
0.001mA≤I<80
mA
Not necessary
Continuous
output possible
DC
0.001mA≤I≤20
mA
Not necessary
Continuous
output possible
GB
15A<I≤32A
(99XX)
At least as long
as the output
time
999.9
3A≤I≤15A
Not necessary
999.9
NOTE: Output Time = Ramp Time + Test Time.

---

## Page 174

GPT-9000/9000A Series User Manual
174
GPT-9801/9802/9803 Dimensions
134.0
POWER
START
STOP
REMOTE
MANU/AUTO
EDIT/SAVE
UTILITY
ESC
PAGE
PASS
FAIL
READY
TEST
GPT-9803
Tester
HIGH  VOLTAGE
CAUTION
5.0 kVAC   MAX.
6.0 kVDC   MAX.
AC / DC  Withstanding  Voltage /
Insulation  Resistance
RETURN
329.7
322.0
147.7
452.0
395.9

---

## Page 175

APPENDIX
175
GPT-9804 Dimensions
POWER
START
STOP
REMOTE
MANU/AUTO
EDIT/SAVE
UTILITY
ESC
PAGE
PASS
FAIL
READY
TEST
HIGH  VOLTAGE
CAUTION
5.0 kVAC   MAX.
6.0 kVDC   MAX.
329.7
322.0
134.0
147.7
458.7
395.9
GPT-9804
Tester
SENSE  H
SOURCE  H
SENSE  L
SOURCE  L
RETURN
AC / DC  Withstanding  Voltage /
Insulation  Resistance / Ground  Bond
GB Rx
HI-POT
IR

---

## Page 176

GPT-9000/9000A Series User Manual
176
GPT-9903 Dimensions
POWER
START
STOP
REMOTE
ESC
PAGE
HIGH  VOLTAGE
CAUTION
5.0 kVAC   MAX.
6.0 kVDC   MAX.
RETURN
PASS
FAIL
READY
TEST
MANU/AUTO
EDIT/SAVE
UTILITY
322.0
134.0
147.7
530.9
587.0
AC / DC  Withstanding  Voltage /
Insulation  Resistance
Tester
GPT-9903

---

## Page 177

APPENDIX
177
GPT-9904 Dimensions
322.0
134.0
147.7
530.9
593.7
Tester
AC / DC  Withstanding  Voltage /
Insulation  Resistance / Ground  Bond
GPT-9904
PASS
FAIL
TEST
READY
CAUTION
HIGH  VOLTAGE
5.0 kVAC   MAX.
6.0 kVDC   MAX.
HI-POT
IR
RETURN
SENSE  L
SOURCE  L
GB Rx
SENSE  H
SOURCE  H
UTILITY
EDIT/SAVE
MANU/AUTO
REMOTE
STOP
START
POWER
ESC
PAGE

---

## Page 178

GPT-9000/9000A Series User Manual
178
GPT-9901A/9902A/9903A Dimensions
POWER
START
STOP
REMOTE
ESC
PAGE
HIGH  VOLTAGE
CAUTION
5.0 kVAC   MAX.
6.0 kVDC   MAX.
RETURN
PASS
FAIL
READY
TEST
MANU/AUTO
EDIT/SAVE
UTILITY
322.0
134.0
147.7
425.9
482.0
AC / DC  Withstanding  Voltage /
Insulation  Resistance
Tester
GPT-9903A

---

## Page 179

APPENDIX
179
Declaration of Conformity (9800)
We
GOOD WILL INSTRUMENT CO., LTD.
declare that the below mentioned product
Type of Product: Electrical Safety Tester
Model Number: GPT-9801, GPT-9802, GPT-9803, GPT-9804
are herewith confirmed to comply with the requirements set out in the
Council Directive on the Approximation of the Law of Member States
relating to Electromagnetic Compatibility (2014/30/EU) and Low Voltage
Directive (2014/35/EU).
For the evaluation regarding the Electromagnetic Compatibility and Low
Voltage Directive, the following standards were applied:
◎ EMC
EN 61326-1
EN 61326-2-1
Electrical equipment for measurement, control and
laboratory use  –– EMC requirements (2013)
Conducted & Radiated Emission
EN 55011: 2009+A1: 2010     Class A
Electrical Fast Transients
EN 61000-4-4: 2012
Current Harmonics
EN 61000-3-2: 2014
Surge Immunity
EN 61000-4-5: 2006
Voltage Fluctuations
EN 61000-3-3: 2013
Conducted Susceptibility
EN 61000-4-6: 2014
Electrostatic Discharge
EN 61000-4-2: 2009
Power Frequency Magnetic Field
EN 61000-4-8: 2010
Radiated Immunity
EN 61000-4-3: 2006 +A2:2010
Voltage Dip/Interruption
EN 61000-4-11: 2004
Low Voltage Equipment Directive  2014/35/EU
Safety Requirements
EN 61010-1: 2010 / EN 61010-2-030: 2010
GOODWILL INSTRUMENT CO., LTD.
No. 7-1, Jhongsing Road, Tucheng District, New Taipei City 236, Taiwan
Tel: +886-2-2268-0389
Fax: +886-2-2268-0639
Web: http://www.gwinstek.com
Email: marketing@goodwill.com.tw
GOODWILL INSTRUMENT (SUZHOU) CO., LTD.
No. 521, Zhujiang Road, Snd, Suzhou Jiansu 215011, China
Tel: +86-512-6661-7177
Fax: +86-512-6661-7277
Web: http://www.instek.com.cn
Email: marketing@instek.com.cn
GOODWILL INSTRUMENT EURO B.V.
De Run 5427A, 5504DG Veldhoven, The Netherlands
Tel: +31-(0)40-2557790
Fax: +31-(0)40-2541194
Email: sales@gw-instek.eu

---

## Page 180

GPT-9000/9000A Series User Manual
180
Declaration of Conformity (GPT-9900/A)
We
GOOD WILL INSTRUMENT CO., LTD.
declare that the below mentioned product
Type of Product: Electrical Safety Tester
Model Number: GPT-9901A, GPT-9902A, GPT-9903, GPT-9903A, GPT-9904
are herewith confirmed to comply with the requirements set out in the
Council Directive on the Approximation of the Law of Member States
relating to Electromagnetic Compatibility (2014/30/EU) and Low Voltage
Directive (2014/35/EU).
For the evaluation regarding the Electromagnetic Compatibility and Low
Voltage Directive, the following standards were applied:
◎ EMC
EN 61326-1
EN 61326-2-1
Electrical equipment for measurement, control and
laboratory use  –– EMC requirements (2013)
Conducted & Radiated Emission
EN 55011: 2009+A1: 2010     Class A
Electrical Fast Transients
EN 61000-4-4: 2012
Current Harmonics
EN 61000-3-2: 2006+A2:2009
Surge Immunity
EN 61000-4-5: 2006
Voltage Fluctuations
EN 61000-3-3: 2008
Conducted Susceptibility
EN 61000-4-6: 2009
Electrostatic Discharge
EN 61000-4-2: 2009
Power Frequency Magnetic Field
EN 61000-4-8: 2010
Radiated Immunity
EN 61000-4-3: 2006 +A2:2010
Voltage Dip/ Interruption
EN 61000-4-11: 2004
Low Voltage Equipment Directive 2014/35/EU
Safety Requirements
EN 61010-1: 2010 / EN 61010-2-030: 2010
GOODWILL INSTRUMENT CO., LTD.
No. 7-1, Jhongsing Road, Tucheng District, New Taipei City 236, Taiwan
Tel: +886-2-2268-0389
Fax: +886-2-2268-0639
Web: http://www.gwinstek.com
Email: marketing@goodwill.com.tw
GOODWILL INSTRUMENT (SUZHOU) CO., LTD.
No. 521, Zhujiang Road, Snd, Suzhou Jiansu 215011, China
Tel: +86-512-6661-7177
Fax: +86-512-6661-7277
Web: http://www.instek.com.cn
Email: marketing@instek.com.cn
GOODWILL INSTRUMENT EURO B.V.
De Run 5427A, 5504DG Veldhoven, The Netherlands
Tel: +31-(0)40-2557790
Fax: +31-(0)40-2541194
Email: sales@gw-instek.eu

---

## Page 181

INDEX
181
INDEX
Accessories ................................. 12
Automatic test
add test ........................................... 84
edit settings ................................... 83
load ................................................. 81
page view ....................................... 87
results ............................................. 94
running a test ................................ 90
saving ............................................. 86
test file name ................................. 85
Caution symbol ............................ 5
Cleaning the instrument ............. 7
Declaration of conformity179, 180
Dimensions ............................... 174
Disposal instructions ................... 7
EN61010
measurement category .................. 6
pollution degree.............................. 7
Environment
safety instruction ............................ 7
External control ........................ 105
Interlock key ................................ 111
overview ...................................... 106
remote operation ........................ 107
remote terminal .......................... 106
signal I/O operation .................. 110
signal I/O overview ................... 108
FAQ ........................................... 162
Front panel diagram .................. 15
GPIB installation ........................ 25
Ground
symbol .............................................. 5
Interlock key ............................. 111
Line voltage selection ................ 23
List of features ............................ 11
Manual tests
ARC mode ..................................... 52
fail mode ........................................ 56
ground mode ................................. 58
max hold ........................................ 57
overview ........................................ 38
pass hold ........................................ 55
ramp up time ................................. 50
results ............................................. 68
running a test ................................ 64
saving ............................................. 63
special mode .................................. 76
sweep ................................................. 76
sweep graph .................................. 79
test filename .................................. 51
test frequency ................................ 43
test function ................................... 41
test limits ........................................ 44
test reference ................................. 46
test selection .................................. 39
test settings .................................... 40
test time .......................................... 47
test voltage ..................................... 42
timing diagrams ........................... 69
Marketing
contact .......................................... 163
Menu tree .................................... 32
Operating precautions ............... 27
Overview ..................................... 10
Package contents ........................ 14
Power on/off
safety instruction ............................ 6
Rear panel diagram ................... 19
Remote control ......................... 112
Command list .............................. 120
Command syntax ....................... 117
function check ............................. 115
interface configuration .............. 113
Service operation
about disassembly .......................... 6
contact .......................................... 163
Specifications ............................ 167
Sweep function ........................... 76
Test errors ................................. 165
UK power cord ............................. 8
Utility settings
buzzer ............................................. 99

---

## Page 182

GPT-9000/9000A Series User Manual
182
Control settings ........................... 102
double action ............................... 102
GPIB .............................................. 100
interface ........................................ 100
key lock ........................................ 102
LCD ................................................. 98
RS232 ............................................ 100
start control ................................. 102
USB ............................................... 100
Warning symbol .......................... 5
Workplace precautions ............. 26
Zeroing ........................................ 73

---
