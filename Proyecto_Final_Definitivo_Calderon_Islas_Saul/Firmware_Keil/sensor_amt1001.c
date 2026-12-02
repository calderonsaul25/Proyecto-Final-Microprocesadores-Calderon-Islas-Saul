#include "sensor_amt1001.h"
#include "config.h"
#include <math.h>
void AMT1001_Convert(float vh,float vt,float *h,float *t){
    *h=vh/0.03f;
    *t=NAN;
    if(!isfinite(vt) || vt<=0.0f || vt>=ADC_VDDA) return;
    float r=R_TIERRA*(SENSOR_VDD/vt-1.0f)-R_SERIE;
    if(r<=0.0f) return;
    *t=1.0f/(1.0f/298.15f+logf(r/10000.0f)/3435.0f)-273.15f;
}
