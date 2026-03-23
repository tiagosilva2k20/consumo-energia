# Calculadora de Consumo de Energia

# Dados preenchidos
aparelho = "Geladeira"
potencia = 150  # watts
horas_dia = 10  # horas por dia

# Processamento
consumo_mensal = (potencia * horas_dia * 30) / 1000

# Cálculo de custo
custo_kwh = 0.75
custo_estimado = consumo_mensal * custo_kwh

# Saída
print("\n--- Resultado ---")
print(f"Aparelho: {aparelho}")
print(f"Consumo estimado: {consumo_mensal:.2f} kWh/mês")
print(f"Custo estimado: R$ {custo_estimado:.2f}")
