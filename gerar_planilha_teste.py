from datetime import datetime, timedelta
import random
import pandas as pd

produtos = [
    ("SKU-001", "Fone Bluetooth TWS Preto", "7891234560016"),
    ("SKU-002", "Cabo USB-C Reforcado 2m", "7891234560023"),
    ("SKU-003", "Suporte Notebook Aluminio", "7891234560030"),
    ("SKU-004", "Mouse Sem Fio Ergonomico", "7891234560047"),
    ("SKU-005", "Teclado Mecanico Compacto", "7891234560054"),
]

clientes = [
    "Ana Souza",
    "Carlos Lima",
    "Mariana Costa",
    "Pedro Santos",
    "Juliana Alves",
    "Lucas Rocha",
    "Fernanda Dias",
    "Rafael Martins",
]

linhas = []
data_base = datetime(2026, 12, 7, 8, 0)
data_envio = "2026-12-08"

for i in range(1, 61):
  pack_id = f"20000095{i:04d}"
  cliente = random.choice(clientes)
  hora_venda = data_base + timedelta(minutes=i * 7)
  qtd_pedidos_no_pacote = random.choices([1, 2, 3], weights=[70, 20, 10])[0]

  for j in range(qtd_pedidos_no_pacote):
    venda_id = f"20000088{i:04d}{j+1}"
    sku, nome_prod, ean = random.choice(produtos)
    qtd_item = random.choice([1, 1, 2])
    linhas.append({
        "Data_Venda": hora_venda.strftime("%Y-%m-%d %H:%M:%S"),
        "Data_Limite_Envio": data_envio,
        "ID_Pacote": pack_id,
        "ID_Venda": venda_id,
        "Comprador": cliente,
        "SKU": sku,
        "Produto": nome_prod,
        "EAN": ean,
        "Quantidade": qtd_item,
    })

df = pd.DataFrame(linhas)
df.to_excel("vendas_ml_teste.xlsx", index=False)
print("SUCESSO: Planilha 'vendas_ml_teste.xlsx' criada!")
