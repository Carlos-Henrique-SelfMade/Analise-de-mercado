import markdown2
from xhtml2pdf import pisa
import os

md_file = r"c:\Users\carlo\Analise de mercado\docs\competitors\benchmark-2026-04-08.md"
pdf_file = r"c:\Users\carlo\Analise de mercado\docs\competitors\benchmark-2026-04-08.pdf"

with open(md_file, "r", encoding="utf-8") as f:
    md_content = f.read()

html_body = markdown2.markdown(
    md_content,
    extras=["tables", "fenced-code-blocks", "header-ids", "strike", "task_list"]
)

css = """
  @page {
    size: A4;
    margin: 2cm 1.8cm 2cm 1.8cm;
  }

  body {
    font-family: Helvetica, Arial, sans-serif;
    font-size: 9.5px;
    line-height: 1.6;
    color: #222222;
    background-color: #ffffff;
  }

  h1 {
    color: #ffffff;
    background-color: #1a3a5c;
    font-size: 17px;
    padding: 12px 16px;
    margin-top: 0;
    margin-bottom: 8px;
  }

  h2 {
    color: #1a3a5c;
    font-size: 13px;
    border-bottom: 2px solid #1a3a5c;
    padding-bottom: 4px;
    margin-top: 22px;
    margin-bottom: 8px;
  }

  h3 {
    color: #2c5f8a;
    font-size: 11px;
    margin-top: 16px;
    margin-bottom: 6px;
    border-left: 4px solid #2c5f8a;
    padding-left: 8px;
  }

  h4 {
    color: #3a7ab5;
    font-size: 10px;
    margin-top: 10px;
    margin-bottom: 4px;
  }

  table {
    border-collapse: collapse;
    width: 100%;
    margin: 10px 0 14px 0;
    font-size: 8px;
  }

  th {
    background-color: #1a3a5c;
    color: #ffffff;
    padding: 6px 7px;
    text-align: left;
    font-weight: bold;
    font-size: 8px;
    border: 1px solid #0e2540;
  }

  td {
    padding: 5px 7px;
    border: 1px solid #d0d8e4;
    vertical-align: top;
  }

  blockquote {
    border-left: 4px solid #2c5f8a;
    margin: 10px 0;
    padding: 8px 14px;
    background-color: #f0f5fa;
    color: #1a3a5c;
    font-style: italic;
    font-size: 9px;
  }

  ul, ol {
    margin: 6px 0;
    padding-left: 22px;
  }

  li {
    margin-bottom: 3px;
  }

  p {
    margin: 6px 0;
  }

  strong {
    color: #1a3a5c;
    font-weight: bold;
  }

  em {
    color: #444444;
  }

  hr {
    border: none;
    border-top: 2px solid #e0e8f0;
    margin: 18px 0;
  }

  code {
    background-color: #f4f4f4;
    padding: 1px 4px;
    font-family: monospace;
    font-size: 8px;
  }
"""

html_full = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<style>
{css}
</style>
</head>
<body>
{html_body}
</body>
</html>"""

with open(pdf_file, "wb") as out_f:
    status = pisa.CreatePDF(html_full, dest=out_f, encoding="utf-8")

if status.err:
    print(f"Erro ao gerar PDF: {status.err}")
else:
    size = os.path.getsize(pdf_file)
    print(f"PDF gerado com sucesso!")
    print(f"Arquivo: {pdf_file}")
    print(f"Tamanho: {size:,} bytes ({size/1024:.1f} KB)")
