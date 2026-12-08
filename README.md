# 📦 Automação de Pré-Empacotamento & Wave Picking (E-commerce / WMS)

> **Prova de Conceito (PoC)** desenvolvida em Python para eliminar gargalos operacionais na expedição de pedidos futuros (Mercado Livre) integrados a fluxos de conferência cega por EAN (WMS idworks).

---

## 🎯 O Problema de Negócio (Gargalo Operacional)
Em operações de e-commerce de alto volume, existem três desafios críticos na rotina de expedição:
1. **Janela Restrita de Etiquetagem:** As etiquetas oficiais de postagem só são liberadas no dia de corte do envio, impedindo a antecipação do empacotamento em dias de menor movimento e gerando sobrecarga nos horários de pico.
2. **Pedidos Múltiplos (Carrinhos):** Um mesmo cliente frequentemente realiza 2 ou 3 compras distintas no mesmo pacote (`Pack ID`), exigindo consolidação manual para evitar envio em caixas separadas.
3. **Conferência Cega por EAN (WMS):** Sistemas de expedição (como o *idworks*) organizam a fila cronologicamente (do pedido mais antigo para o mais novo) em ondas (*picklists*) de 50 pacotes e exigem a bipagem individual do código de barras (**EAN-13**) de cada produto — o que impediria fechar a caixa antecipadamente sem abrir a embalagem novamente no dia do despacho.

---

## 💡 A Solução Desenvolvida
Desenvolvi um pipeline automatizado em **Python** que lê a base de vendas futuras, estrutura a operação antes da liberação das etiquetas oficiais e gera **Pré-Etiquetas Térmicas (100x150 mm)** prontas para impressão e bipagem externa:

* **Consolidação Inteligente (`Pandas`):** Agrupa automaticamente múltiplos pedidos (`Order IDs`) vinculados ao mesmo pacote (`Pack ID`) e comprador.
* **Sincronização de Wave Picking:** Ordena os pacotes cronologicamente (mais antigo $\rightarrow$ mais novo) e segmenta a fila em **Lotes de 50 unidades**, espelhando exatamente as ondas de separação dos operadores no WMS.
* **Geração de Pré-Etiquetas com EAN (`FPDF2` + `Python-Barcode`):** Emite um arquivo PDF dimensionado para impressoras térmicas (10x15 cm) contendo:
  * Identificação destacada do **Lote (Onda)** e posição na fila (`1/50` a `50/50`);
  * Data limite de envio e dados do comprador;
  * Checklist de SKUs com os **códigos de barras EAN-13** de cada item impressos na parte externa, permitindo bipagem direta no WMS sem violar a embalagem já lacrada.

---

## 🛠️ Tecnologias Utilizadas
* **Python 3.x**
* **Pandas & OpenPyXL:** Tratamento, ordenação cronológica e agrupamento relacional de bases de pedidos.
* **FPDF2:** Geração automatizada de documentos PDF em formato térmico padronizado (`100mm x 150mm`).
* **Python-Barcode & Pillow:** Renderização dinâmica de códigos de barras no padrão `EAN-13` / `Code128`.

---

## 🔒 Governança e Privacidade (LGPD)
Em conformidade com boas práticas de Segurança da Informação e LGPD, **nenhum dado real de clientes ou operações foi utilizado neste repositório**. O projeto inclui um script gerador de dados sintéticos (`gerar_planilha_teste.py`) que simula cenários reais de carrinhos múltiplos e filas de expedição para validação técnica.

---

## 🚀 Como Executar o Projeto

1. **Instale as dependências:**
   ```bash
   pip install pandas openpyxl fpdf2 python-barcode pillow
   ```

2. **Gere a base de pedidos simulada:**
   ```bash
   python gerar_planilha_teste.py
   ```

3. **Execute o gerador de pré-etiquetas:**
   ```bash
   python gerar_pre_etiquetas.py
   ```
   *O arquivo `pre_etiquetas_idworks_10x15.pdf` será gerado na pasta raiz, pronto para impressão térmica ou visualização em folha A4 (modo 2 páginas por folha).*

---

## 🌐 Executive Summary (English)
This Proof of Concept (PoC) automates e-commerce pre-packing and wave picking workflows. Built with **Python (Pandas, FPDF2, Python-Barcode)**, the tool consolidates multi-order carts by `Pack ID`, sorts orders chronologically into 50-unit picking waves synchronized with WMS workflows, and generates 100x150mm thermal pre-labels embedded with product `EAN-13` barcodes—enabling external barcode scanning and eliminating peak-hour shipping bottlenecks.
