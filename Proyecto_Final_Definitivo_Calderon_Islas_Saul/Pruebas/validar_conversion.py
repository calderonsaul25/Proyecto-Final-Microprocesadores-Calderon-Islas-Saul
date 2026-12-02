"""Prueba de software con datos nominales de la hoja de datos, no mediciones.
Requiere GCC (o CC), Python y matplotlib para la grafica.
"""
import csv, ctypes, math, os, pathlib, subprocess, tempfile, sys
root=pathlib.Path(__file__).resolve().parents[1]
fw=root/'Firmware_Keil'
sys.path.insert(0,str(root/'Gateway_Python'))
from registrar import parse_record
# Tabla detallada RNor (kOhm), AMT1001, paginas impresas 5-7.
ref=[(0,28.2671),(10,18.2801),(20,12.1505),(25,10.0),(30,8.2786),(40,5.7680),(50,4.1012),(60,2.9704)]
with tempfile.TemporaryDirectory() as d:
    lib=pathlib.Path(d)/('sensor.dll' if os.name=='nt' else 'sensor.so')
    subprocess.run([os.environ.get('CC','gcc'),'-shared','-O2',*(['-fPIC'] if os.name!='nt' else []),str(fw/'sensor_amt1001.c'),'-o',str(lib),'-lm'],check=True)
    conv=ctypes.CDLL(str(lib)).AMT1001_Convert
    conv.argtypes=[ctypes.c_float,ctypes.c_float,ctypes.POINTER(ctypes.c_float),ctypes.POINTER(ctypes.c_float)]; conv.restype=None
    def convert(vh,vt):
        h,t=ctypes.c_float(),ctypes.c_float(); conv(vh,vt,ctypes.byref(h),ctypes.byref(t)); return h.value,t.value
    def counts(v): return round(v*4095/3.3)
    def volts(c): return c*3.3/4095
    rows=[]
    for t,r in ref:
        v=5*15/(10+15+r); c=counts(v); _,calc=convert(1.5,volts(c)); rows.append((t,r,v,c,calc,calc-t))
    herrors=[abs(convert(volts(counts(h*.03)),1.5)[0]-h) for h in range(0,101,10)]
    assert math.isnan(convert(1.5,0)[1]); assert math.isnan(convert(1.5,3.3)[1]); assert max(abs(r[-1]) for r in rows)<1
    assert parse_record('3000,50.00,25.00,1.500,2.143') is not None
    for bad in ['# comment','abc','3000,nan,25,1.5,2.143','3000,101,25,1.5,2.143','3000,50,inf,1.5,2.143']:
        assert parse_record(bad) is None
    out=pathlib.Path(__file__).parent
    with (out/'conversion_teorica.csv').open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['T_referencia_C','R_NTC_kohm','V_teorico','ADC_cuentas','T_calculada_C','error_C']); w.writerows(rows)
    summary=f'Maximo error absoluto T (8 puntos): {max(abs(r[-1]) for r in rows):.4f} C\nMaximo error absoluto humedad (11 puntos): {max(herrors):.4f} %RH\nParser: 1 trama valida y 5 invalidas, OK\nNo son mediciones fisicas ni pruebas de puerto serie.\n'
    (out/'resultados.txt').write_text(summary,encoding='utf-8'); print(summary)
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(5,2.6)); ax.plot([r[0] for r in rows],[r[-1] for r in rows],'o-',color='#303030'); ax.axhline(0,color='0.6',lw=.7); ax.set(xlabel='Temperatura de referencia (°C)',ylabel='Error de cálculo (°C)'); ax.grid(alpha=.25); fig.tight_layout(); fig.savefig(out/'error_conversion.png',dpi=180); plt.close(fig)
