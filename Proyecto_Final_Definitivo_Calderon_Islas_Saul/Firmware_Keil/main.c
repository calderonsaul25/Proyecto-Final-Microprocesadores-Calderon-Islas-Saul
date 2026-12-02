#include "reg.h"
#include "config.h"
#include "adc_dma.h"
#include "uart.h"
#include "sensor_amt1001.h"
#include <stdio.h>
#include <math.h>
/* HSI 8 MHz after reset; SysTick polling, no interrupt. */
static void wait_ms(unsigned n){
    R(0xe000e014)=7999; R(0xe000e018)=0; R(0xe000e010)=5;
    while(n--){while(!(R(0xe000e010)&(1u<<16))){} }
    R(0xe000e010)=0;
}
int main(void){
    uint16_t a[2]; unsigned long ms=0; char line[100];
    UART1_Init(); ADC_DMA_Init();
    UART1_SendString("# ms,humedad_pct,temperatura_C,Vhum,Vntc\r\n");
    for(;;){
        wait_ms(PERIODO_MS); ms+=PERIODO_MS;
        if(!ADC_DMA_Read(a)){UART1_SendString("# error ADC/DMA\r\n");continue;}
        float vh=a[0]*ADC_VDDA/4095.0f, vt=a[1]*ADC_VDDA/4095.0f,h,t;
        AMT1001_Convert(vh,vt,&h,&t);
        if(!isfinite(t)||h<0||h>100||t< -0.5f||t>60.5f){
            UART1_SendString("# lectura fuera de rango\r\n");continue;
        }
        snprintf(line,sizeof line,"%lu,%.2f,%.2f,%.3f,%.3f\r\n",ms,h,t,vh,vt);
        UART1_SendString(line);
    }
}
