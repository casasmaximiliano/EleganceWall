"""REGLAS.md -> PDF. Uso: NODE_PATH no hace falta; python3 reglas_pdf.py SALIDA.pdf"""
import os, subprocess, sys, tempfile
import markdown
AQUI = os.path.dirname(os.path.abspath(__file__))
t = markdown.markdown(open(os.path.join(AQUI, "..", "REGLAS.md")).read(), extensions=["tables", "sane_lists"])
css = """body{font:10.5pt/1.45 'Liberation Sans','DejaVu Sans',sans-serif;color:#222}h1{font-size:24pt;color:#14805a;margin:0 0 6pt}
h2{font-size:15pt;color:#14805a;border-bottom:2px solid #ffc83c;padding-bottom:3pt;margin:15pt 0 6pt;break-after:avoid}
h3{font-size:11.5pt;margin:12pt 0 5pt;break-after:avoid}table{border-collapse:collapse;width:100%;margin:6pt 0 10pt}
th,td{border:1px solid #cdd8d3;padding:5pt 7pt;text-align:left;vertical-align:top;font-size:9.5pt}th{background:#e4f5ed}
tr{break-inside:avoid}li{margin:2pt 0;break-inside:avoid}"""
h = tempfile.mktemp(suffix=".html")
open(h, "w").write(f"<!doctype html><html lang=es><meta charset=utf-8><title>Reglas de Bombolín y sus amigos</title><style>{css}</style>{t}")
js = """const{chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.argv[2]);await p.pdf({path:process.argv[3],format:'A4',margin:{top:'13mm',bottom:'14mm',left:'15mm',right:'15mm'},
displayHeaderFooter:true,headerTemplate:'<span></span>',footerTemplate:'<div style="font-size:8px;width:100%;text-align:center;color:#777"><span class=pageNumber></span> / <span class=totalPages></span></div>'});await b.close()})()"""
j = tempfile.mktemp(suffix=".js"); open(j, "w").write(js)
subprocess.run(["node", j, h, os.path.abspath(sys.argv[1])], check=True)
