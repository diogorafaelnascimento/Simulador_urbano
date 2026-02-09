print('\nSIMULADOR URBANO – ILHAS DE CALOR (v1.0)\n')

area_lote = float(input('Informe a área do lote (m²): '))
area_construida = float(input('Informe a área construída total (m²): '))
area_permeavel = float(input('Informe o percentual de área permeável (%): '))
unidades = int(input('Informe o número de unidades habitacionais: '))
largura_via = float(input('Informe a largura da via adjacente (m): '))

arborizacao = int(input('Há arborização viária? (1 = Sim | 0 = Não): '))

# Conversão de área para hectares
area_lote_ha = area_lote / 10000

# Indicadores urbanos
taxa_ocupacao = area_construida / area_lote
taxa_impermeabilizacao = 100 - area_permeavel
area_por_unidade = area_construida / unidades
densidade_habitacional = unidades / area_lote_ha

if taxa_impermeabilizacao > 70 and taxa_ocupacao > 0.7 and arborizacao == 0:
    classificacao = 'ALTA propensão à formação de ilha de calor urbana'
elif 40 <= taxa_impermeabilizacao <= 70:
    classificacao = 'MÉDIA propensão à formação de ilha de calor urbana'
else:
    classificacao = 'BAIXA propensão à formação de ilha de calor urbana'

print('\n--- RELATÓRIO URBANO SIMPLIFICADO ---\n')

print(f'Área do lote: {area_lote:.2f} m²')
print(f'Área construída: {area_construida:.2f} m²')
print(f'Taxa de ocupação: {taxa_ocupacao:.2f}')
print(f'Taxa de impermeabilização: {taxa_impermeabilizacao:.1f}%')
print(f'Área construída por unidade: {area_por_unidade:.2f} m²')
print(f'Densidade habitacional: {densidade_habitacional:.2f} unidades/ha')

if arborizacao == 1:
    print('Arborização viária: Presente')
else:
    print('Arborização viária: Ausente')

print('\nClassificação final:')
print(classificacao)

print('\n----------------------------------')
print('Simulação concluída.')