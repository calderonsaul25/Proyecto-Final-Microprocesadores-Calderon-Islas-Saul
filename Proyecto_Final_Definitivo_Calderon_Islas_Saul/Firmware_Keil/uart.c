#include "reg.h"
#include "uart.h"
void UART1_Init(void){
 R(RCC+0x18)|=(1u<<2)|(1u<<14);
 R(GPIOA+4)=(R(GPIOA+4)&~(0xfu<<4))|(0xbu<<4);
 R(UART+8)=833; /* 8 MHz / 9600 */
 R(UART+0xc)=(1u<<13)|(1u<<3);
}
void UART1_SendString(const char *s){while(*s){while(!(R(UART)&(1u<<7))){} R(UART+4)=(unsigned char)*s++;}}
