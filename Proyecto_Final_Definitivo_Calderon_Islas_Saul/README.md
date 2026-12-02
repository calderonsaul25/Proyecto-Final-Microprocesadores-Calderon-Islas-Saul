# Sistema de registro ambiental AMT1001

**Calderon Islas Saul** · Microprocesadores · FES Cuautitlán, UNAM · 01/12/2026

Proyecto individual: adquisición de temperatura y humedad con STM32F103C8, ADC1, DMA1, USART1, FTDI y registro en Python.

## Contenido
- [Escrito académico (PDF)](Documentacion/Escrito_Proyecto_Final.pdf)
- [Diagrama eléctrico (PDF)](Documentacion/Diagrama_electrico.pdf)
- `Firmware_Keil/AMT1001.uvprojx`: proyecto preparado para Keil MDK, Arm Compiler 6; fuentes C y archivo scatter incluidos.
- `Gateway_Python/`: receptor serial, CSV y gráficas.
- `Pruebas/`: programa de prueba, CSV de conversión teórica, gráfica de error y resultados verificables de software.

## Montaje y ejecución
1. Consultar el diagrama. Sensor a 5 V regulados; Hout a PA0; Tout por resistencia serie de 10 kΩ hacia PA1, con 15 kΩ desde PA1 a tierra. Resistencias de 1 %. Verificar previamente que ambas entradas analógicas no superen VDDA real. Usar tierra común, FTDI de lógica 3.3 V, PA9 a RXD.
2. Abrir el proyecto en Keil con el paquete STM32F1xx y Arm Compiler 6. Revisar la configuración de memoria y ST-Link, compilar y programar la tarjeta. No añadir otro startup.
3. En una terminal dentro de `Gateway_Python`, ejecutar:
   ```powershell
   py -m pip install -r requirements.txt
   py registrar.py --port COM5
   ```
   Sustituir COM5 por el puerto real. Detener con Ctrl+C y ejecutar `py graficar.py mediciones_amt1001.csv`.
4. Conservar el CSV de lecturas reales y las gráficas para la revisión.

## Estado de validación
La conversión C fue compilada y ejecutada con GCC en computadora; se probaron ocho valores nominales de temperatura y once de humedad. También se verificó el analizador de tramas de Python y la sintaxis de los módulos de periféricos con Clang para Cortex-M3. No se ha compilado ni enlazado el proyecto en Keil, ni se ha realizado una prueba con el sensor físico. Las librerías originales del curso no están disponibles; se utilizan módulos C propios por registros. Los archivos de `Pruebas` no son mediciones ambientales.
