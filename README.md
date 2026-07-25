# 🛠️ Agente de Instrumentación de Laboratorio (EPF Lab Demo)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python: 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

Este repositorio contiene la prueba de concepto para la **automatización autónoma de instrumentación de laboratorio utilizando Inteligencia Artificial y Agentes Cognitivos**. 

El sistema está diseñado en torno al comprobador de seguridad eléctrica **GW Instek GPT-9803** (Safety Tester 3-en-1) y demuestra cómo un agente de IA puede escanear puertos de comunicación, procesar manuales técnicos en PDF, generar clases de control (drivers) en Python y desplegar una interfaz gráfica (HMI) funcional en minutos.

> [!WARNING]
> **AVISO IMPORTANTE DE VALIDACIÓN**
> El código provisto en este repositorio **NO está validado experimentalmente ni certificado** para entornos de producción o pruebas de seguridad reales. Su propósito es únicamente didáctico e ilustrativo del potencial de la IA en ingeniería de automatización.
>
> Este desarrollo es una versión simplificada ("de demostración") de una plataforma de automatización de líneas de producción real, completa y robusta, la cual **sí fue validada y desplegada con éxito para una empresa del sector industrial**. 
> 
> ¡Te animamos a continuar el desarrollo, realizar pruebas de validación con instrumentación real, expandir los drivers y compartir tus resultados!

---

## 🏗️ Arquitectura del Proyecto

El flujo de trabajo automatizado por el agente sigue este esquema:

```mermaid
graph TD
    A[COM Port Scanner] -->|Detecta *IDN?| B[Identificación del Equipo]
    B -->|Búsqueda Web| C[Manual PDF del GPT-9803]
    C -->|convert_pdf_to_md.py| D[Manual estructurado en Markdown]
    D -->|Extracción de comandos SCPI| E[Informe de Comandos]
    E -->|Generación de Driver| F[gpt9803.py: Driver robusto con PySerial]
    F -->|Construcción de GUI| G[gui.py: HMI con Tkinter en Hilo Secundario]
    G -->|Control Directo| H[Instrumento Físico GW Instek]
```

---

## 📁 Componentes Principales

El proyecto se compone de los siguientes archivos y carpetas:

1. **Driver del Dispositivo ([gpt9803.py](gpt9803.py))**: 
   - Implementa la clase controladora del comprobador de seguridad eléctrica GW Instek GPT-9803.
   - Maneja la conexión y desconexión segura mediante un administrador de contexto (`__enter__`/`__exit__`).
   - Envía comandos SCPI sobre RS-232 y valida los límites de seguridad en Python antes de transmitirlos a la máquina física.
   - Realiza consultas constantes de errores mediante `SYSTem:ERRor?`.

2. **Panel de Control HMI ([gui.py](gui.py))**:
   - Una interfaz gráfica de usuario construida con Tkinter.
   - Utiliza hilos de ejecución (`threading`) independientes para evitar que la interfaz se congele durante la comunicación o la prueba.
   - Cuenta con un indicador visual dinámico que parpadea en naranja/rojo durante la inyección de tensión y muestra resultados claros de **PASS** / **FAIL**.
   - Refresca las lecturas en tiempo real a una frecuencia estable de 3 Hz.

3. **Herramientas de Soporte ([scan_ports.py](scan_ports.py) y [convert_pdf_to_md.py](convert_pdf_to_md.py))**:
   - `scan_ports.py`: Script estilo sonar que consulta todos los puertos COM enviando un `*IDN?` para localizar equipos activos de manera automatizada.
   - `convert_pdf_to_md.py`: Conversor automatizado de PDF a Markdown para facilitar que un LLM o agente busque de forma semántica o indexada la sintaxis de comandos.

4. **Skill de Agente (`instrumentation-automator/`)**:
   - Contiene la definición y el workflow (`SKILL.md`) que instruye a un Agente de Inteligencia Artificial para que ejecute de manera autónoma el ciclo de vida completo de escaneo, documentación, generación de código e HMI.

---

## 🛠️ Requisitos e Instalación

Para ejecutar este proyecto en tu entorno local, clona este repositorio y sigue los pasos a continuación:

### 1. Requisitos de Hardware y Software
- Python 3.8 o superior.
- Cable Serie Null Modem (DB9 hembra a DB9 hembra cruzado) o cable USB (Virtual COM) si tu instrumento lo soporta.
- Comprobador de seguridad eléctrica GW Instek GPT-9803 o equivalente (puedes adaptar la clase para otros modelos de la serie GPT-9800/9900).

### 2. Instalación de Dependencias
Instala los paquetes necesarios a través de `pip`:
```bash
pip install pyserial pymupdf
```

### 3. Descubrimiento de Instrumentos
Para descubrir a qué puerto COM está conectado tu equipo:
```bash
python scan_ports.py
```

### 4. Lanzar la Interfaz Gráfica (HMI)
Una vez identificado el puerto (ejemplo: `COM3`), puedes iniciar la consola gráfica de control:
```bash
python gui.py
```
*Desde la interfaz gráfica podrás seleccionar el tipo de ensayo (ACW, DCW, IR), definir el voltaje, configurar los límites de corriente o resistencia, subir la configuración al paso de memoria 1 del equipo, y activar o detener los ensayos de forma remota.*

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Consulta el archivo `LICENSE` para más detalles.

---

## 🚀 ¡Colabora y Valida!

Este repositorio busca demostrar que la ingeniería de automatización puede potenciarse exponencialmente mediante el uso de inteligencia artificial. Si cuentas con un laboratorio equipado, te invitamos a:
1. **Validar experimentalmente** el comportamiento del driver `gpt9803.py`.
2. Expandir el soporte a otras funciones (como las pruebas de enlace a tierra - Ground Bond - soportadas por los modelos 9804/9904).
3. Diseñar pruebas unitarias simuladas para comprobar la tolerancia a fallos en la comunicación serie.
4. ¡Crear un Pull Request con tus mejoras!
