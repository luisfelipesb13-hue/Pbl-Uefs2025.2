import os
#Função com a biblioteca os para limpar o terminal
def limpar():
    os.system('cls')
#Print Formatado das Tabelas da Mega Senna, da Quina e da Lotofácil:
mega_sena=(''' 
                            \033[0;30;43m>MEGA SENA<\033[m
    Destinação  ////////////////////////////////// Percentual sobre a arrecadação total
Prêmio Bruto Total->  46% 
           
    Sena->..........................................35% do prémio bruto
    Quina->  .......................................19% do prémio bruto
    Quadra->  ......................................19% do prémio bruto
    Acumula para concursos finais 0 ou 5->  ........22% do prêmio bruto
    Mega da virada->  ..............................5% do prêmio bruto

Seguridade Social->  ...............................17,32%
Fundo Nacional de Cultura (FNC)->  .................3%
Comitê Olímpico e Paralímpio-> .....................1,7%
Fundo Penitenciário Nacional(FUNPEN)-> .............3,14%
Fundo Nacionl de Segurança Pública (FNSP)-> ........9,26%
Custos operacionais (CAIXA)-> ......................9,57%
Outro encargos e taxas legais->.....................10,01%''')
quina=('''                          
                            \33[0;30;41m> QUINA <\033[m
Destinação ////////////////////////////////// Percentual sobre a arrecadação total
    Prêmio Bruto Total-> 50%
    Quina->........................................35% do prêmio Bruto
    Quadra->.......................................15% do prêmio Bruto
    Terno->........................................10% do prêmio Bruto
    Quina de São João (acúmulo anual)-> ...........15% do prêmio Bruto
    Acúmulo quando ninguém acerta Quina->..........15% do prêmio Bruto
    Acúmulo para próximo concurso-> ...............10% do prêmio Bruto
       
Seguridade Social->  ..............................17,32%
Fundo Nacional de Cultura (FNC)->..................3%
Comitê Olímpico e Paralímpio->.....................1,7%
Fundo Penitenciário Nacional(FUNPEN)->.............3,14%
Fundo Nacionl de Segurança Pública (FNSP)->........9,26%
Custos operacionais (CAIXA)->......................9,57%
Outro encargos e taxas legais->....................6,01%''')
lotofacil=(''' 
                            \33[0;30;42m>LOTOFÁCIL<\033[m
Destinação  ////////////////////////////////////// Percentual sobre a arrecadação total
Prêmio Bruto Total->...............................43,35%
           
    Prêmios principais (15 e 14 acertos)->.........62% do prêmio bruto
    Lotofácil da Independência( acúmulo anual)->...13% do prêmio bruto
    Acúmulo para fianl 0 (15 acertos)->............10% do prêmio bruto
    Premiação fixa (11,12,13 acertos->.............15% do prêmio bruto

Seguridade Social-> ...............................17,32%
Fundo Nacional de Cultura (FNC)->..................3%
Comitê Olímpico e Paralímpio->.....................1,7%
Fundo Penitenciário Nacional(FUNPEN)->.............3,14%
Fundo Nacionl de Segurança Pública (FNSP)->........9,26%
Custos operacionais (CAIXA)->......................9,57%''')
option=0
while option!='4':
    #Variáveis do Acumulo dos Sorteios:
#Mega Senna
    acum_senna_6a=0
    acum_senna_5a=0
    acum_senna_4a=0
    acum_senna_0or5=0
    acum_senna_virada=0
    num_sorteios_mega=0
    total_acum_prem_mega=0
    total_acum_arc_mega=0
    fundos_acum_mega=0
#Quina
    acum_quina_5a=0
    acum_quina_4a=0
    acum_quina_3a=0
    acum_quina_sj=0
    acum_quina_f5=0
    acum_quina_prx=0
    num_sorteio_quina=0
    total_acum_prem_quina=0
    total_acum_arc_quina=0
    fundos_acum_quina=0
#Lotofácil
    acum_loto_princ=0
    acum_loto_princ_14a=0
    acum_loto_premfx_11a=0
    acum_loto_premfx_12a=0
    acum_loto_premfx_13a=0
    acum_loto_indep=0
    acum_loto_f0=0
    num_sorteio_loto=0
    total_acum_prem_loto=0
    total_acum_arc_loto=0
    fundos_acum_loto=0

    
#Print Menu Principal:
    print(print('''\nSEJA BEM VINDO À CALCULADORA DE LOTERIAS!!! \n   
    [1]VIZUALIZAR TABELAS
    [2]REALIZAR O CÁLCULO
    [3]EXIBIR ESTATÍSTICAS COMPARATIVAS
    [4]SAIR DO PROGRAMA\n'''))

    option=input('Digite a opção selecionada: ')
    tabot=0 #Variável para alterar o menu das tabelas
    calopt=0 #Varialvel para alterar o menu do cálculo
    estatopt=0 #Variável para alterar o menu das estatísticas.
   
    if option=='1':
        limpar()
        
        while tabot!='4':
            #Varíaveis comparativas:
            lot_mais_rent_jogador=0
            lot_mais_rent_caixa=0
            lot_mais_rent_fundos=0
            mais_rentavel_jogador=0
            aux_media_prem=''
            media_prem_per_sort_mega=0
            media_prem_per_sort_quina=0
            media_prem_per_sort_loto=0

            print('''Deseja vizualizar a Tabela de qual Loteria?
                [1]LOTOFÁCIL
                [2]MEGA SENNA
                [3]QUINA
                [4]RETORNAR AO MENU INICIAL''')
            tabot=input('Digite a Tabela desejada: ')
            if tabot=='1':
                limpar()
                print(lotofacil)
            elif tabot=='2':
                limpar()
                print(mega_sena)
            elif tabot=='3':
                limpar()
                print(quina)
            elif tabot=='4':
                limpar()
                print('\033[1;30;47mVoltei ao Menu Principal!!\033[m')
            else:
                limpar()
                print('Esse Valor não é compatível')
    
    elif option=='2':
        limpar()
       
        while calopt!='4':
            print('''De Qual Loteria deseja Realizar o Cálculo?\n
            [1]LOTOFÁCIL
            [2]MEGA SENNA
            [3]QUINA
            [4]RETORNAR AO MENU INICIAL\n''')
            calopt=input('Digite a Tabela desejada: ')
        #LOTOFACÍL
            if calopt=='1':
        
            #Iput das informações do usuário:
                valor_cada_aposta=float(input('Digite o valor de cada aposta: '))
                num_de_apostas=int(input('Digite o Número de apostas realizadas: '))
                valor_arc_loto=num_de_apostas*valor_cada_aposta
                num_sort=int(input('Digite o número do Sorteio: '))
                sort_especial_choice_loto=0
                sort_especial_choice_loto=int(input('''Qual Sorteio deseja Calcular:\n
                [1]LotoFácil
                [2]Lotofácil da Independência (sorteio especial)\n \nDigite 1 ou 2:'''))
                #Cálculo do prêmio bruto em caso de sorteio especial e/ou sorteio final 0:
                match sort_especial_choice_loto:
                    case 1:
                        if num_sort%10==0:
                            pmbt_loto=(valor_arc_loto*0.4335)+acum_loto_f0
                        else:
                            pmbt_loto=(valor_arc_loto*0.4335)
                    case 2:
                        if num_sort%10==0:
                            pmbt_loto=(valor_arc_loto*0.4335)+acum_loto_f0+acum_loto_indep
                            acum_loto_indep=0
                        else:
                            pmbt_loto=(valor_arc_loto*0.4335)+acum_loto_indep
                            acum_loto_indep=0
            #Valores específicos das Premiações
                loto_indep=pmbt_loto*0.13
                acum_loto_indep+=loto_indep
            #Prêmios Principais:
                prem_princ_loto=pmbt_loto*0.62
            
            #Prêmios Fixos:
                prem_fix_loto=(pmbt_loto*0.15)
                prem_fix_loto_11a=(pmbt_loto*0.15)/3
                prem_fix_loto_12a=(pmbt_loto*0.15)/3
                prem_fix_loto_13a=(pmbt_loto*0.15)/3
  
            #Acumulo dos sorteios com Final 0
                if num_sort%10==0:
                    acum_loto_f0=pmbt_loto*0.10
                else:
                    acum_loto_f0=+pmbt_loto*0.10
                
            #Variáveis case, 
                caso_prem_princ=0
                caso_prem_princ_14a=0
                caso_prem_fx_11a=0
                caso_prem_fx_12a=0
                caso_prem_fx_13a=0
            #Print dos Valores Obitidos no Cálculo da Lotofácil: 
                print(f'''                  LOTOFÁCIL
Prêmio Bruto Total->...............................R${pmbt_loto:2f}
           
    Prêmios principais (15 e 14 acertos)->.........R${prem_princ_loto:2f}
    Lotofácil da Independência( acúmulo anual)->...R${loto_indep:2f}
    Acúmulo para fianl 0 (15 acertos)->............R${acum_loto_f0:2f}
    Premiação fixa (11,12,13 acertos->.............R${prem_fix_loto:2f}

Seguridade Social->  ...............................R${valor_arc_loto*0.1732:2f}
Fundo Nacional de Cultura (FNC)->  .................R${valor_arc_loto*0.3:2f}
Comitê Olímpico e Paralímpio-> .....................R${valor_arc_loto*0.017:2f}
Fundo Penitenciário Nacional(FUNPEN)-> .............R${valor_arc_loto*0.0314:2f}
Fundo Nacionl de Segurança Pública (FNSP)-> ........R${valor_arc_loto*0.0926:2f}
Custos operacionais (CAIXA)-> ......................R${valor_arc_loto*0.0957:2f}
Outro encargos e taxas legais->.....................R${valor_arc_loto*0.1266:2f}''')
                
            #Match case para identificar se haverá acumulo nos premios caso não haja ganhadores:
                #Para 15 acertos do prêmio Principal:
                caso_prem_princ=int(input(''''Algum dos jogadores obteve o prêmio principal(15 ou 14 acertos)?
                        [1]Sim
                        [2]Nao\n Digite 1 ou 2:'''))
                match caso_prem_princ:
                    case 1:
                        acum_loto_princ=0
                        num_ganhadores_loto_princ=int(input('Quantos Ganhadores? '))
                        print(f'Nos premios principais, o número de ganhadores foi {num_ganhadores_loto_princ:2f} e cada um recebeu R${prem_princ_loto/num_ganhadores_loto_princ:2f}')
                    case 2:
                        acum_loto_princ_15a+=prem_princ_15a_loto
                        print(f'O valor de R${acum_loto_princ_15a:2f} foi acumulado para os prêmios principais do Próximo Sorteio.')
                 #Para 14 acertos do prêmio Principal:
                caso_prem_princ_14a=int(input(''''Algum dos jogadores obteve 14 acertos?
                        [1]Sim
                        [2]Nao\n Digite 1 ou 2:'''))
                match caso_prem_princ_14a:
                    case 1:
                        acum_loto_princ_14a=0
                        num_ganhadores_loto_princ_14a=int(input('Quantos Ganhadores? '))
                        print(f'Nos premios principais, na faixa de 14 acertos o número de ganhadores foi {num_ganhadores_loto_princ_14a} e cada um recebeu R${prem_princ_14a_loto/num_ganhadores_loto_princ_14a}')
                    case 2:
                        acum_loto_princ_14a+=prem_princ_14a_loto
                        print(f'O valor de R${acum_loto_princ_14a} foi acumulado para os prêmios principais do Próximo Sorteio.')
                #Para 13 Acertos do Prêmio fixo:
                caso_prem_fx_13a=int(input(''''Algum dos jogadores obteve 11 acertos?
                        [1]Sim
                        [2]Nao\n Digite 1 ou 2:'''))
                match caso_prem_fx_13a:
                    case 1: 
                        acum_loto_premfx_13a=0
                        num_ganhadores_loto_premfx_13a=int(input('Quantos Ganhadores? '))
                        print(f'Nos premios Fixos,na faixa de 13 acertos o número de ganhadores foi {num_ganhadores_loto_premfx_13a} e cada um recebeu R${prem_fix_loto_13a/num_ganhadores_loto_premfx_13a}')
                    case 2:
                            acum_loto_premfx_13a+=prem_fix_loto_13a
                            print(f'O valor de R${acum_loto_premfx_13a} foi acumulado para os prêmios fixos do Próximo Sorteio.')
                #Para 12 acertos do Prêmio fixo:
                caso_prem_fx_12a=int(input(''''Algum dos jogadores obteve 11 acertos?
                                        [1]Sim
                                        [2]Nao\n Digite 1 ou 2:'''))
                match caso_prem_fx_12a:
                    case 1: 
                        acum_loto_premfx_12a=0
                        num_ganhadores_loto_premfx_12a=int(input('Quantos Ganhadores? '))
                        print(f'Nos premios Fixos,na faixa de 12 acertos o número de ganhadores foi {num_ganhadores_loto_premfx_12a} e cada um recebeu R${prem_fix_loto_12a/num_ganhadores_loto_premfx_12a}')
                    case 2:
                        acum_loto_premfx_12a+=prem_fix_loto_12a
                        print(f'O valor de R${acum_loto_premfx_12a} foi acumulado para os prêmios fixos do Próximo Sorteio.')            
                #Para 11 acertos do Prêmio fixo:
                caso_prem_fx_11a=int(input(''''Algum dos jogadores obteve 11 acertos?
                        [1]Sim
                        [2]Nao\n Digite 1 ou 2:'''))
                match caso_prem_fx_11a:
                    case 1: 
                        acum_loto_premfx_11a=0
                        num_ganhadores_loto_premfx_11a=int(input('Quantos Ganhadores? '))
                        print(f'Nos premios Fixos,na faixa de 11 acertos o número de ganhadores foi {num_ganhadores_loto_premfx_11a} e cada um recebeu R${prem_fix_loto_11a/num_ganhadores_loto_premfx_11a}')
                    case 2:
                        acum_loto_premfx_11a+=prem_fix_loto_11a
                        print(f'O valor de R${acum_loto_premfx_11a} foi acumulado para os prêmios fixos do Próximo Sorteio.')
                total_acum_prem_loto+=pmbt_loto
                total_acum_arc_loto+=valor_arc_loto
                num_sorteio_loto+=1
                
        #MEGA SENNA:
            
            elif calopt=='2':
            
            #Iput das informações do usuário:
                sort_especial_choice_mega=0
                sort_especial_choice_mega=int(input('''Qual Sorteio deseja Calcular:\n
                [1]Mega Senna
                [2]Mega da Virada(sorteio especial)\n \nDigite 1 ou 2:'''))
                
                valor_cada_aposta=float(input('Digite o valor de cada aposta: '))
                num_de_apostas=int(input('Digite o Número de apostas realizadas: '))
                valor_arc_mega=num_de_apostas*valor_cada_aposta
                num_sort=int(input('Digite o número do Sorteio: '))
                match sort_especial_choice_mega:
                    case 1:
            #Condicional que adiciona adiciona o acumulo da Mega da Virada ao prêmio bruto aninhada com a condicional que adiciona o valor acumulado dos sorteios final 0 ou 5 ao prêmio bruto
                        if num_sort%5==0:
                            pmbt_mega=(valor_arc_mega*0.46)+acum_senna_0or5
                        else:
                            pmbt_mega=(valor_arc_mega*0.46)
                    case 2:
                        if num_sort%5==0:
                            pmbt_mega=(valor_arc_mega*0.46)+acum_senna_0or5+acum_senna_virada
                            acum_senna_virada=0
                        else:
                            pmbt_mega=(valor_arc_mega*0.46)+acum_senna_virada 
                            acum_senna_virada=0       

            #Varíaveis do cálculo de cada prêmio da Mega senna:
                senna_prem=(pmbt_mega*0.35)+acum_senna_6a
                quina_prem=(pmbt_mega*0.19)+acum_senna_5a
                quadra_prem=(pmbt_mega*0.19)+acum_senna_4a
                virada=(pmbt_mega*0.05)
            #Condicional que evita o acumulo da mega da virada após o sorteio:
                if sort_especial_choice_mega==2:
                    acum_senna_virada=0
                else:
                    acum_senna_virada+=virada
            #Condicional do acumulo para os sorteios de final 0 ou 5:
                if num_sort%5==0:
                    acum_senna_0or5=pmbt_mega*0.22
                else:
                    acum_senna_0or5+=pmbt_mega*0.22
                acum_senna_virada+=virada
            
            #Variáveis do Match case para identificar se haverá acumulo nos prêmios, casa não haja ganhadores
                caso_6a=0
                caso_5a=0
                caso_4a=0
            
            #Print dos Valores Obitidos no Cálculo da Mega Senna: 
                print(f'''                  \033[0;30;43m>MEGA SENA<\033[m
Prêmio bruto........................................R${pmbt_mega:2f}\n 
    Sena->..........................................R${senna_prem:2f}
    Quina->  .......................................R${quadra_prem:2f}
    Quadra->  ......................................R${quadra_prem:2f}
    Acumulado para concursos finais 0 ou 5- ........R${acum_senna_0or5:2f}
    Mega da virada->  ..............................R${acum_senna_virada:2f}
Seguridade Social->  ...............................R${valor_arc_mega*0.1732:2f}
Fundo Nacional de Cultura (FNC)->  .................R${valor_arc_mega*0.3:2f}
Comitê Olímpico e Paralímpio-> .....................R${valor_arc_mega*0.017:2f}
Fundo Penitenciário Nacional(FUNPEN)-> .............R${valor_arc_mega*0.0314:2f}
Fundo Nacionl de Segurança Pública (FNSP)-> ........R${valor_arc_mega*0.0926:2f}
Custos operacionais (CAIXA)-> ......................R${valor_arc_mega*0.0957:2f}
Outro encargos e taxas legais->.....................R${valor_arc_mega*0.1001:2f}''')
               
        #Match case para identificar se haverá acumulo nos premios caso não haja ganhadores:
                #Para a Senna
                caso_6a=int(input('''Houveram ganhadores na Senna?
                      [1]Sim
                      [2]Não\nDigite 1 ou 2:'''))
                match caso_6a:
                    case 1:
                        acum_senna_6a=0
                        num_ganhadores_senna_6a=int(input('Quantos Ganhadores? '))
                        print(f'Foram {num_ganhadores_senna_6a} ganhadores na faixa de 5 acertos, cada ganhador ficou com R${senna_prem/num_ganhadores_senna_6a}')
                    case 2:
                        acum_senna_6a+=senna_prem
                        print(f'O valor de R${acum_senna_6a} foi acumulado para 6 acertos do Próximo Sorteio.')
                #Para a Quina :
                caso_5a=int(input('''Houveram ganhadores na Quina?
                      [1]Sim
                      [2]Não\nDigite 1 ou 2:'''))
                match caso_5a:
                    case 1:
                        acum_senna_5a=0
                        num_ganhadores_senna_5a=int(input('Quantos Ganhadores? '))
                        print(f'Foram {num_ganhadores_senna_5a} ganhadores na faixa de 5 acertos, cada ganhador ficou com R${quina_prem/num_ganhadores_senna_5a}')
                    case 2:
                        acum_senna_5a+=quina_prem
                        print(f'O valor de R${acum_senna_5a} foi acumulado para 5 acertos do Próximo Sorteio.')
                #Para a Quadra :
                caso_4a=int(input('''Houveram ganhadores na Quadra?
                      [1]Sim
                      [2]Não\nDigite 1 ou 2:'''))
                match caso_4a:
                    case 1:
                        acum_senna_4a=acum_senna_4a=0
                        num_ganhadores_senna_4a=int(input('Quantos Ganhadores? '))
                        print(f'Foram {num_ganhadores_senna_4a} ganhadores na faixa de 4 acertos, cada ganhador ficou com R${quadra_prem/num_ganhadores_senna_4a}')
                    case 2:
                        acum_senna_4a+=quadra_prem
                        print(f'O valor de R${acum_senna_4a} foi acumulado para 4 acertos do Próximo Sorteio.')
                    #Varíaveis do cálculo de cada prêmio da Mega senna:
                total_acum_prem_mega+=pmbt_mega
                total_acum_arc_mega+=valor_arc_mega
                num_sorteios_mega+=1
                

                print(total_acum_prem_mega)
                print(num_sorteios_mega)
        #QUINA:
            
            elif calopt=='3':
                #Iput das informações do usuário:
                sort_especial_choice_quina=0
                sort_especial_choice_quina=int(input('''Qual Sorteio deseja Calcular:\n
                [1]Quina
                [2]Quina de São João (sorteio especial)\n \nDigite 1 ou 2:'''))

                num_sort=int(input('Digite o número do Sorteio: '))
                valor_cada_aposta=float(input('Digite o valor de cada aposta'))
                num_de_apostas=int(input('Digite o Número de apostas realizadas'))
                valor_arc_quina=valor_cada_aposta*num_de_apostas
                if sort_especial_choice_quina==1:
                    if num_sort%5==0 and num_sort%10!=0:
                        pmbt_quina=(valor_arc_quina)*0.5+acum_quina_f5+acum_quina_prx
                    else:
                        pmbt_quina=(valor_arc_quina)*0.5+acum_quina_prx
                elif sort_especial_choice_quina==2:
                    if num_sort%5==0 and num_sort%10!=0:
                        pmbt_quina=(valor_arc_quina)*0.5+acum_quina_f5+acum_quina_prx+acum_quina_sj
                        acum_quina_sj=0
                    else:
                        pmbt_quina=(valor_arc_quina)*0.5+acum_quina_prx+acum_quina_sj
                        acum_quina_sj=0

            #Variáveis de Cálculo Quina:
                prem_5a_quina=(pmbt_quina*0.35)+acum_quina_5a
                prem_4a_quina=(pmbt_quina*0.15)+acum_quina_4a
                prem_3a_quina=(pmbt_quina*0.10)+acum_quina_4a
                quina_sao_joao=pmbt_quina*0.15
                prox_concurso=pmbt_quina*0.10
                acum_quina_prx+=prox_concurso
                acum_quina_sj+=quina_sao_joao

            #Acumulo em Caso de Sorteio com final 5:
                if num_sort%5==0 and num_sort%10!=0:
                    acum_quina_f5=pmbt_quina*0.15
                else:
                    acum_quina_f5+=pmbt_quina*0.15
                print(f''' Prêmio Bruto Total-> {pmbt_quina:2f}
    Quina->........................................R${prem_5a_quina:2f}
    Quadra->.......................................R${prem_4a_quina:2f}
    Terno->........................................R${prem_3a_quina:2f}
    Quina de São João (acúmulo anual)-> ...........R${acum_quina_sj:2f}
    Acúmulo Para sorteio de Final 5->..............R${acum_quina_f5:2f}
    Acúmulo para próximo concurso-> ...............R${acum_quina_prx:2f}       
Seguridade Social->  ...............................R${valor_arc_quina*0.1732:2f}
Fundo Nacional de Cultura (FNC)->  .................R${valor_arc_quina*0.3:2f}
Comitê Olímpico e Paralímpio-> .....................R${valor_arc_quina*0.017:2f}
Fundo Penitenciário Nacional(FUNPEN)-> .............R${valor_arc_quina*0.0314:2f}
Fundo Nacionl de Segurança Pública (FNSP)-> ........R${valor_arc_quina*0.0926:2f}
Custos operacionais (CAIXA)-> ......................R${valor_arc_quina*0.0957:2f}
Outro encargos e taxas legais->.....................R${valor_arc_quina*0.0601:2f}''')
                
        #Match case acumulo caso não haja ganhadores:
                quina_caso_5a=0
                quina_caso_4a=0
                quina_caso_3a=0
            
            #5 acertos:
                quina_caso_5a=int(input('''Houveram ganhadores na Quina?
                      [1]Sim
                      [2]Não\nDigite 1 ou 2:'''))
                match quina_caso_5a:
                    case 1:
                        acum_quina_5a=0
                        num_ganhadores_quina_5a=int(input('Digite o Número de Ganhadores da Quina: '))
                        print(f'Na faixa de 5 acertos da Quina houveram, {num_ganhadores_quina_5a}, sendo assim do prêmio de R${prem_5a_quina} para 5 acertos cada um ficou com {prem_5a_quina/num_ganhadores_quina_5a}')
                    case 2:
                        acum_quina_5a+=prem_5a_quina
                        print(f'O valor de R${prem_5a_quina} foi acumulado para o Próximo Sorteio.')
                    
            #4 acertos:
                quina_caso_4a=int(input('''Houveram ganhadores na Quadra?
                      [1]Sim
                      [2]Não\nDigite 1 ou 2:'''))
                match quina_caso_4a:
                    case 1:
                        acum_quina_4a=0
                        num_ganhadores_quina_4a=int(input('Digite o Número de Ganhadores da Quadra: '))
                        print(f'Na faixa de 4 acertos da "Quina" houveram, {num_ganhadores_quina_4a}, sendo assim do prêmio de R${prem_4a_quina} para 4 acertos cada um ficou com {prem_4a_quina/num_ganhadores_quina_4a}')
                    case 2:
                        acum_quina_4a+=prem_4a_quina
                        print(f'O valor de R${prem_4a_quina} foi acumulado para a faixa de 4 acertos do o Próximo Sorteio.')
                
            #3 acertos:
                quina_caso_3a=int(input('''Houveram ganhadores no Terno?
                      [1]Sim
                      [2]Não\nDigite 1 ou 2:'''))
                match quina_caso_3a:
                    case 1:
                        acum_quina_3a=0
                        num_ganhadores_quina_3a=int(input('Digite o Número de Ganhadores no Terno'))
                        acum_quina_3a+=prem_3a_quina
                        print(f'Na faixa de 4 acertos da "Quina" houveram, {num_ganhadores_quina_4a}, sendo assim do prêmio de R${prem_4a_quina} para 4 acertos cada um ficou com {prem_4a_quina/num_ganhadores_quina_4a}')
                    case 2:
                        acum_quina_3a+=prem_3a_quina
                        print(f'O valor de R${prem_3a_quina} foi acumulado para a faixa de 3 acertos do Próximo Sorteio.')
                total_acum_prem_quina+=pmbt_quina
                total_acum_arc_quina+=valor_arc_quina
                num_sorteio_quina+=1
                print(total_acum_arc_quina)
                print(num_sorteio_quina)
            elif calopt=='4':
                limpar()
                print('\033[1;30;47mVoltando ao Menu Principal!!\033[m\n\n')
    elif option=='3':
       
        print(num_sorteios_mega)
       
        
    elif option=='4': 
        print('Obrigado por usar a Calculadora!!!!')
    else:
        limpar()
        print('Esse valor não é compatível')
    