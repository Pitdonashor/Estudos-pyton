#include <stdio.h>
#include <time.h>

typedef struct {
    int dia;
    int mes;
    int ano;
} Data;

int main() {
    
time_t t = time(NULL);
struct tm *data_sistema = localtime(&t);
Data data_hoje;
data_hoje.dia = data_sistema->tm_mday;
data_hoje.mes = data_sistema->tm_mon + 1;
data_hoje.ano = data_sistema->tm_year + 1900;

    
int dia_adm, mes_adm, ano_adm;
int ano_casa, meses_soma, meses_total, ano_meses, meses_inicial;
int dia_nascimento, mes_nascimento, ano_nascimento;
int dia, mes, ano;
int diatotal, mestotal, anototal;

printf("Qual o dia do nascimento ?\n");
scanf("%d", &dia_nascimento);
printf("Qual o mes do nascimento ?\n");
scanf("%d", &mes_nascimento);
printf("Qual o ano do nascimento ?\n");
scanf("%d", &ano_nascimento);
printf("Qual o dia da contratação ?\n");
scanf("%d", &dia_adm);
printf("Qual o Mes da contratação ?\n");
scanf("%d", &mes_adm);
printf("Qual o Ano da contratação ?\n");
scanf("%d", &ano_adm);

ano_casa = data_hoje.ano - ano_adm - 1;
ano_meses = ano_casa * 12;
meses_inicial = 12 - mes_adm;
meses_soma = meses_inicial + data_hoje.mes;
meses_total = meses_soma + ano_meses;

ano = data_hoje.ano - ano_nascimento - 1;
mes = 11 - mes_nascimento + data_hoje.mes;
dia = dia_nascimento - data_hoje.dia;

if (dia -= 0)
{
    mes + 1;
    if (mes = 12)
    {
        ano + 1;
    }
    
}else printf("%d anos %d meses %d dias\n", ano, mes, dia); 






printf("%d meses de empresa\n", meses_total);



    
    
    
return 0;

}