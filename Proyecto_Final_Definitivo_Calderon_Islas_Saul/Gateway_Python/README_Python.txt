GATEWAY EN PYTHON

1) Instalar Python 3.
2) Abrir terminal en esta carpeta:
   py -m pip install -r requirements.txt
3) Conectar el FTDI a USB y revisar el puerto en Administrador de dispositivos.
4) Ejecutar:
   py registrar.py --port COM5
   Cambiar COM5 por el puerto real. En Linux, por ejemplo /dev/ttyUSB0.
5) Detener con Ctrl+C. El archivo mediciones_amt1001.csv se crea en esta carpeta.
6) Graficar:
   py graficar.py mediciones_amt1001.csv

El programa espera una línea por muestra:
tiempo_ms,humedad_pct,temperatura_C,Vhum,Vntc
El script ignora encabezados que comienzan con # y líneas que no cumplen el formato.
No incluye datos ficticios ni crea mediciones si el microcontrolador no transmite.
