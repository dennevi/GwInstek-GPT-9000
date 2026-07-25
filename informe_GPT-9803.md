# Informe de Instrumentación: GW Instek GPT-9803

Este documento contiene una descripción detallada, las especificaciones de interfaz serie y la lista estructurada de comandos SCPI para la automatización y control remoto del comprobador de seguridad eléctrica **GW Instek GPT-9803**.

El manual de usuario oficial ha sido descargado en el proyecto:
* **Archivo local:** [instek-gpt-9800-series-user-manual.pdf](file:///d:/PropuestaCanalYoutube/2026-07-24-AgenteInstrumentacionLAB/instek-gpt-9800-series-user-manual.pdf)

---

## 1. Descripción General del Instrumento
El **GW Instek GPT-9803** es un analizador de seguridad eléctrica ("safety tester") de grado profesional tipo **3-en-1**. Está diseñado para realizar las pruebas reglamentarias más críticas de seguridad en dispositivos y componentes electrónicos, cumpliendo con estándares internacionales como IEC, EN, UL, CSA, GB y JIS.

### Funciones Principales
1. **Prueba de Tensión Soportada AC (AC Withstanding / ACW):** Verifica si el aislamiento del producto soporta altas tensiones en corriente alterna (hasta 5kV AC).
2. **Prueba de Tensión Soportada DC (DC Withstanding / DCW):** Evalúa la rigidez dieléctrica en corriente continua (hasta 6kV DC).
3. **Prueba de Resistencia de Aislamiento (Insulation Resistance / IR):** Mide la resistencia efectiva del aislamiento en un rango de 1MΩ a 9500MΩ con tensiones de prueba seleccionables (50V, 100V, 250V, 500V, 1000V DC).

---

## 2. Configuración de Comunicación Serial (RS-232C)

Para comunicar un PC o agente inteligente con el instrumento utilizando el puerto RS-232C trasero, se deben configurar los siguientes parámetros:

### Parámetros de Puerto Serie
* **Baud Rate (Velocidad):** Seleccionable en el menú: `9600`, `19200`, `38400`, `57600`, o `115200` bps (Normalmente por defecto a `9600` o `115200`).
* **Data Bits (Bits de Datos):** `8`
* **Parity (Paridad):** `None` (Ninguna)
* **Stop Bits (Bits de Parada):** `1`
* **Flow Control (Control de Flujo):** `None`
* **Cable Requerido:** Cable Serie de módem nulo (**Null Modem Cable / DB9 hembra a hembra cruzado**).

### Configuración en el Instrumento (Menú Físico)
1. Pulse la tecla **[UTILITY]** en el panel frontal.
2. Navegue con las teclas de software hasta la página **Interface**.
3. Cambie el parámetro de conexión a **RS-232** (o **USB** si usa el puerto USB tipo B Virtual COM).
4. Configure el **BaudRate** y **Parity** deseados usando la rueda de control y confirme con **[ENTER]**.

### Protocolo de Línea
* **Terminador de Comando:** Cada comando o consulta enviado al dispositivo debe terminar estrictamente con un carácter de salto de línea: **`\n`** (LF / Line Feed, equivalente a `0x0A` o `^j`).
* **Modo Remoto ("RMT"):** En cuanto el equipo recibe el primer comando a través del puerto serie, se activa el indicador **"RMT"** en la pantalla y el panel frontal queda bloqueado (excepto el botón físico **STOP** por razones de seguridad). Para volver a habilitar el control manual del teclado, pulse el botón físico **STOP** en el panel frontal (el equipo volverá al estado READY).

---

## 3. Estructura de Comandos SCPI

El protocolo sigue las normas SCPI estándar basadas en rutas de comandos de árbol y separados por dos puntos (`:`). Acepta formato largo y corto (las letras mayúsculas indican el comando corto aceptado).

### 3.1. Comandos del Sistema (System)
Permiten configurar parámetros generales de pantalla, avisos sonoros y diagnóstico:

| Comando SCPI | Tipo | Descripción |
| :--- | :--- | :--- |
| `SYSTem:LCD:CONTrast <1-8>` | Set/Query | Ajusta el contraste de la pantalla LCD (1: bajo, 8: alto). |
| `SYSTem:LCD:BRIGhtness <1-2>` | Set/Query | Ajusta el brillo de la pantalla LCD (1: oscuro, 2: brillante). |
| `SYSTem:BUZZer:PSOUND {ON\|OFF}` | Set/Query | Activa/desactiva el pitido para un juicio de **PASS**. |
| `SYSTem:BUZZer:FSOUND {ON\|OFF}` | Set/Query | Activa/desactiva el pitido para un juicio de **FAIL**. |
| `SYSTem:BUZZer:PTIMe <0.2-999.9>` | Set/Query | Ajusta la duración del sonido de PASS en segundos. |
| `SYSTem:BUZZer:FTIMe <0.2-999.9>` | Set/Query | Ajusta la duración del sonido de FAIL en segundos. |
| `SYSTem:ERRor?` | Query | Devuelve los errores acumulados en la cola del buffer (ej: `0,"No Error"`). |
| `SYSTem:GPIB:VERSion?` | Query | Consulta la versión de la interfaz GPIB conectada. |

---

### 3.2. Comandos de Función (Function)
Se utilizan para arrancar/detener ensayos y adquirir medidas:

| Comando SCPI | Tipo | Descripción |
| :--- | :--- | :--- |
| `FUNCtion:TEST {ON\|OFF}` | Set/Query | **ON:** Arranca el ensayo configurado. **OFF:** Detiene el ensayo en curso. |
| `MEASure<x>?` | Query | Retorna los parámetros y resultados del test. En modo MANU no requiere parámetro (`MEAS?`). En modo AUTO se puede indicar el paso: `MEASure1?` a `MEASure16?`. |
| `MAIN:FUNCtion {MANU\|AUTO}` | Set/Query | Selecciona el modo de operación de la pantalla principal (Manual o Automático). |

---

### 3.3. Configuración de Pruebas Manuales (`MANU`)
Sirven para definir y editar parámetros para cada uno de los 100 bloques de memoria de pruebas manuales.

#### Configuración General de Paso
* `MANU:STEP <0-100>`: Selecciona el número de paso manual a editar/cargar.
* `MANU:NAME <string>`: Asigna un nombre al paso (máx 10 caracteres, empieza por letra).
* `MANU:INITial`: Restablece los parámetros del paso seleccionado a los valores de fábrica.
* `MANU:EDIT:MODE {ACW\|DCW\|IR\|GB}`: Configura el tipo de test para el paso.
* `MANU:RTIMe <0.1-999.9>`: Define el tiempo de rampa de subida de voltaje (en segundos).

#### Parámetros AC Withstanding (ACW)
* `MANU:ACW:VOLTage <0.050-5.000>`: Define tensión de prueba en kV AC.
* `MANU:ACW:CHISet <0.001-40.00>`: Límite superior de corriente de fuga (High Limit) en mA.
* `MANU:ACW:CLOSet <0.000-39.99>`: Límite inferior de corriente de fuga (Low Limit) en mA.
* `MANU:ACW:TTIMe {<0.5-999.9>\|OFF}`: Duración de la prueba en segundos o desactivado (OFF).
* `MANU:ACW:FREQuency {50\|60}`: Frecuencia de salida de tensión AC (en Hz).
* `MANU:ACW:REF <mA>`: Ajusta el valor de corriente de referencia.
* `MANU:ACW:ARCCurrent <mA>`: Límite de corriente de detección de arco eléctrico.

#### Parámetros DC Withstanding (DCW)
* `MANU:DCW:VOLTage <0.050-6.000>`: Define tensión de prueba en kV DC.
* `MANU:DCW:CHISet <0.001-10.00>`: Límite superior de corriente en mA.
* `MANU:DCW:CLOSet <0.000-9.999>`: Límite inferior de corriente en mA.
* `MANU:DCW:TTIMe {<0.5-999.9>\|OFF}`: Duración de la prueba en segundos o desactivado (OFF).
* `MANU:DCW:REF <mA>`: Corriente de referencia.
* `MANU:DCW:ARCCurrent <mA>`: Límite de corriente de arco.

#### Parámetros Insulation Resistance (IR)
* `MANU:IR:VOLTage <0.050-1.000>`: Tensión de salida en kV DC.
* `MANU:IR:RHISet {<MΩ>\|NULL}`: Límite superior de resistencia (o `NULL` para apagar).
* `MANU:IR:RLOSet <0.1-9500>`: Límite inferior (resistencia mínima) en MΩ.
* `MANU:IR:TTIMe <0.5-999.9>`: Temporizador del ensayo de aislamiento en segundos.
* `MANU:IR:REF <MΩ>`: Resistencia de referencia.

#### Parámetros Ground Bond (GB) *(Modelos GPT-9804 / GPT-9904)*
* `MANU:GB:CURRent <3.00-32.00>`: Corriente de prueba de tierra en Amperios.
* `MANU:GB:RHISet <mΩ>`: Resistencia máxima de tierra admisible (High Limit).
* `MANU:GB:RLOSet <mΩ>`: Resistencia mínima de tierra admisible (Low Limit).
* `MANU:GB:TTIMe <0.5-999.9>`: Duración del ensayo de tierra.
* `MANU:GB:FREQuency {50\|60}`: Frecuencia de la prueba en Hz.
* `MANU:GB:REF <mΩ>`: Resistencia de referencia.
* `MANU:GB:ZEROCHECK {ON\|OFF}`: Activa/desactiva la compensación de resistencia del cable de prueba.

#### Configuración de Utilidades de Prueba Manual
* `MANU:UTILity:ARCMode {ON\|OFF\|ON-CONT}`: Comportamiento de detección de arco.
* `MANU:UTILity:PASShold {ON\|OFF\|<tiempo>}`: Tiempo de espera en pantalla tras un PASS.
* `MANU:UTILity:FAILmode {ON\|OFF}`: Si está ON, bloquea el equipo tras un FAIL hasta pulsar STOP.
* `MANU:UTILity:MAXHold {ON\|OFF}`: Muestra en pantalla el valor máximo medido durante el test.
* `MANU:UTILity:GROUNDMODE {ON\|OFF}`: Configuración de modo a tierra física.
* `MANU<x>:EDIT:SHOW?`: Devuelve todos los parámetros del paso de memoria manual indexado `<x>`.

---

### 3.4. Comandos de Barrido (Sweep) *(Solo serie GPT-9900/9900A)*
Permiten registrar curvas de respuesta en tiempo real:

* `SWEEP:DATA:STATus?`: Consulta el estado de los datos del barrido.
* `SWEEP<x>:DATA:SHOW?`: Muestra los puntos medidos en el barrido indexado `<x>`.
* `SWEEP:GRAPh:SHOW {ON\|OFF}`: Dibuja la gráfica de barrido en pantalla.
* `SWEEP:GRAPh:LINE <NR1>`: Configura límites de líneas en gráfica.
* `SWEEP:STARt:TIME <segundos>`: Configura el instante inicial de muestreo.

---

### 3.5. Comandos de Secuencias Automáticas (AUTO)
Permiten programar y enlazar secuencias de hasta 16 pasos individuales:

* `AUTO:STEP <1-100>`: Selecciona el paso automático de memoria principal.
* `AUTO<x>:PAGE:SHOW?`: Muestra información de los pasos enlazados en el índice `<x>`.
* `AUTO:PAGE:MOVE <pasoA>,<pasoB>`: Mueve un paso de la secuencia.
* `AUTO:PAGE:SWAP <pasoA>,<pasoB>`: Intercambia el orden de dos pasos.
* `AUTO:PAGE:SKIP {ON\|OFF}`: Salta o ejecuta un paso específico de la cadena.
* `AUTO:PAGE:DEL`: Elimina el paso seleccionado de la secuencia.
* `AUTO:NAME <string>`: Asigna nombre a la secuencia automática.
* `AUTO:EDIT:ADD <modo_test>,<paso_manu>`: Añade un ensayo manual a la secuencia.
* `TESTok:RETurn {ON\|OFF}`: Si está ON, el secuenciador continúa con los siguientes pasos del test automático incluso si ocurre un fallo (FAIL) intermedio.

---

### 3.6. Comandos Comunes e Interfaces IEEE 488.2 / SCPI
* `*CLS`: Borra registros de estado, cola de errores y alarmas.
* `*IDN?`: Devuelve la información de identificación del fabricante y modelo.
* `*SRE <valor>`: Service Request Enable (registro de habilitación de servicio).
* `*RMTOFF`: **Cerrar sesión remota programáticamente.** Apaga el indicador **RMT** del frontal y devuelve de inmediato el control físico del teclado al panel del comprobador.

---

### 3.7. Formato Típico de Respuesta de `MEASure?`
Al interrogar `MEASure?` (o `MEAS?`), el equipo devuelve una cadena separada por comas con el estado de las variables físicas en tiempo real:

`[Modo de Test],[Juicio/Estado],[Voltaje Medido],[Valor Físico Medido],[Tiempo]`

* **Parámetros devueltos:**
  * **Modo de Test:** `ACW`, `DCW`, `IR` o `GB`.
  * **Juicio / Estado:**
    * `TEST`: Prueba en ejecución activa.
    * `PASS`: Prueba finalizada con éxito.
    * `FAIL`: Prueba fallida (superados límites de fuga o aislamiento).
    * `VIEW`: Visualización en pantalla de resultados estáticos.
  * **Voltaje Medido:** Voltaje de salida con unidad (`X.XXXkV`).
  * **Valor Físico Medido:** Corriente de fuga con unidad (`X.XXXmA`) o Resistencia de aislamiento (`XXXXMΩ` o `----Mohm` si no se puede medir).
  * **Tiempo:** `T=XXX.Xs` (tiempo de test completado) o `R=XXX.Xs` (tiempo de rampa o transcurrido).

* *Ejemplo PASS en ACW:* `ACW , PASS , 1.500kV , 0.123mA , T=005.0s`
* *Ejemplo FAIL en Aislamiento (IR):* `IR  , FAIL , 0.500kV , 0.050MΩ , T=002.1s`
* *Ejemplo En Progreso en DCW:* `DCW , TEST , 3.000kV , 0.005mA , T=003.4s`
