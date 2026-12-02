#ifndef SENSOR_AMT1001_H
#define SENSOR_AMT1001_H
void AMT1001_Convert(float humidity_voltage, float ntc_voltage,
                     float *humidity_pct, float *temperature_c);
#endif
