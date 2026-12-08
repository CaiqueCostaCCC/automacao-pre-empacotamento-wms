import os
import barcode
from barcode.writer import ImageWriter
from fpdf import FPDF
import pandas as pd

# 1. Ler a planilha de pedidos
df = pd.read_excel("vendas_ml_teste.xlsx", dtype={"EAN": str})

# 2. Ordenar do mais antigo para o mais novo (ordem da picklist do idworks)
df = df.sort_values(by="Data_Venda", ascending=True)

# 3. Agrupar itens que vao no mesmo pacote (carrinhos multiplos)
pacotes = (
    df.groupby(["Data_Venda", "Data_Limite_Envio", "ID_Pacote", "Comprador"])
    .apply(
        lambda x: pd.Series({
            "Vendas": ", ".join(x["ID_Venda"].astype(str).unique()),
            "Itens": list(
                zip(x["SKU"], x["Produto"], x["EAN"], x["Quantidade"])
            ),
        })
    )
    .reset_index()
)

# Criar Lotes (Ondas) de 50 pacotes
pacotes = pacotes.sort_values(by="Data_Venda", ascending=True).reset_index(
    drop=True
)
pacotes["Lote_Picklist"] = (pacotes.index // 50) + 1
pacotes["Posicao_No_Lote"] = (pacotes.index % 50) + 1

# 4. Criar PDF no formato Termico 100mm x 150mm
pdf = FPDF(orientation="P", unit="mm", format=(100, 150))
pdf.set_auto_page_break(auto=False)

for idx, row in pacotes.iterrows():
  pdf.add_page()

  # Tarja superior: Lote de 50 e Data de Envio
  pdf.set_font("Arial", "B", 11)
  pdf.cell(
      0,
      9,
      f"LOTE {row['Lote_Picklist']:02d} (Pct {row['Posicao_No_Lote']}/50) | ENVIO:"
      f" {row['Data_Limite_Envio']}",
      border=1,
      ln=1,
      align="C",
  )
  pdf.ln(2)

  # Identificacao do Cliente e Pacote
  pdf.set_font("Arial", "B", 10)
  pdf.cell(0, 6, f"Cliente: {str(row['Comprador'])[:36]}", ln=1)
  pdf.set_font("Arial", "", 8)
  pdf.cell(0, 5, f"Pack ID: {row['ID_Pacote']}", ln=1)
  pdf.multi_cell(0, 4, f"Vendas: {row['Vendas']}")
  pdf.ln(2)

  # Lista de Produtos + Codigo de Barras EAN para bipar no idworks
  pdf.set_font("Arial", "B", 9)
  pdf.cell(0, 6, "ITENS & CODIGOS EAN PARA BIPAGEM:", border="B", ln=1)
  pdf.ln(2)

  for item_i, (sku, prod, ean, qtd) in enumerate(row["Itens"]):
    if pdf.get_y() > 125:
      pdf.set_font("Arial", "I", 8)
      pdf.cell(0, 5, "... mais itens neste pacote", ln=1)
      break

    pdf.set_font("Arial", "B", 8)
    pdf.cell(0, 5, f"[{qtd}x] {sku} - {str(prod)[:34]}", ln=1)

    tipo_bc = "ean13" if len(ean) == 13 and ean.isdigit() else "code128"
    bc_obj = barcode.get(tipo_bc, ean, writer=ImageWriter())
    img_nome = bc_obj.save(f"tmp_ean_{idx}_{item_i}")

    pdf.image(img_nome, x=15, y=pdf.get_y(), w=65, h=14)
    pdf.ln(16)

    if os.path.exists(img_nome):
      os.remove(img_nome)

pdf.output("pre_etiquetas_idworks_10x15.pdf")
print("SUCESSO: PDF 'pre_etiquetas_idworks_10x15.pdf' gerado!")
