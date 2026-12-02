#include "reg.h"
#include "adc_dma.h"
static volatile uint16_t samples[2];
void ADC_DMA_Init(void){
 R(RCC+0x18)|=(1u<<2)|(1u<<9); R(RCC+0x14)|=1;
 R(GPIOA)&=~0xffu; /* PA0/PA1 analog */
 R(RCC+4)&=~(3u<<14); /* ADC clock PCLK2/2 = 4 MHz */
 R(ADC+4)=1u<<8; /* scan */
 R(ADC+8)=(1u<<8)|(7u<<17)|(1u<<20)|1u;
 R(ADC+0x10)=63u; /* 239.5 cycles both channels */
 R(ADC+0x2c)=1u<<20; R(ADC+0x34)=1u<<5;
 for(volatile unsigned i=0;i<1000;i++){}
 R(ADC+8)|=1u<<3; while(R(ADC+8)&(1u<<3)){}
 R(ADC+8)|=1u<<2; while(R(ADC+8)&(1u<<2)){}
 R(DMA+8)=0; R(DMA+0x10)=ADC+0x4c; R(DMA+0x14)=(uint32_t)(uintptr_t)samples;
}
int ADC_DMA_Read(uint16_t out[2]){
 R(DMA+8)=0; R(DMA+4)=15; R(DMA+0xc)=2;
 R(DMA+8)=(1u<<7)|(1u<<8)|(1u<<10)|1u;
 R(ADC+8)|=1u<<22;
 unsigned timeout=1000000;
 while(!(R(DMA)&(1u<<1)) && --timeout){if(R(DMA)&(1u<<3))break;}
 int ok=(R(DMA)&(1u<<1))!=0; R(DMA+8)=0;
 if(ok){out[0]=samples[0];out[1]=samples[1];} return ok;
}
