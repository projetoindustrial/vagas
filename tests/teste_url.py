#!/usr/bin/env python3
"""VAG-102: ida, volta e link direto para vaga, empresa e filtro combinado, sobre o site do repositório.
Uso: pip install playwright==1.63.0 && playwright install chromium && python3 tests/teste_url.py
Não usa rede externa e não depende de uma vaga específica (os dados mudam a cada publicação)."""
import os, re, sys, threading, functools, http.server
from playwright.sync_api import sync_playwright

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

class Mudo(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass

falhas = []
def ok(nome, cond, extra=""):
    print(("PASSA " if cond else "FALHA ") + nome + ("" if cond else "  " + str(extra)))
    if not cond: falhas.append(nome)

srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Mudo, directory=RAIZ))
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = "http://127.0.0.1:%d/index.html" % srv.server_address[1]

with sync_playwright() as p:
    nav = p.chromium.launch()
    ctx = nav.new_context(viewport={"width": 360, "height": 800}, service_workers="block")
    ctx.route(re.compile(r"^https://"), lambda r: r.abort())
    erros = []

    def abrir(url=BASE):
        pg = ctx.new_page(); pg.on("pageerror", lambda e: erros.append(str(e)))
        pg.goto(url); pg.wait_for_selector("#m .cnt", timeout=60000); pg.wait_for_timeout(600)
        return pg
    def esperar(pg): pg.wait_for_timeout(900)
    titulos = lambda pg: pg.locator("#m .card:has([data-d]) h3").all_inner_texts()[:10]
    contagem = lambda pg: pg.locator("#m .cnt").last.inner_text().split("·")[0].strip()
    modal = lambda pg: pg.locator(".modal")
    titulo_modal = lambda pg: modal(pg).locator("h2, h3").first.inner_text().strip()

    # 1. vaga: abrir muda o endereço; o link abre a mesma vaga; voltar (do navegador e do botão) devolve a lista no lugar
    pg = abrir(); lista = titulos(pg)
    botao = pg.locator("#m [data-d]").nth(4); botao.scroll_into_view_if_needed(); pg.wait_for_timeout(300)
    y = pg.evaluate("scrollY"); botao.click(); esperar(pg); url = pg.url
    ok("vaga: endereço identifica a vaga", "vaga=" in url, url)
    titulo = titulo_modal(pg) if modal(pg).count() else None
    q = abrir(url); ok("vaga: link direto abre a mesma vaga", modal(q).count() == 1 and titulo_modal(q) == titulo, url); q.close()
    pg.go_back(); esperar(pg)
    ok("vaga: voltar do navegador fecha e mantém lista e posição", modal(pg).count() == 0 and titulos(pg) == lista and abs(pg.evaluate("scrollY") - y) < 60, (pg.url, y, pg.evaluate("scrollY")))
    pg.go_forward(); esperar(pg); ok("vaga: avançar reabre", modal(pg).count() == 1 and titulo_modal(pg) == titulo, pg.url)
    pg.click("#fx"); esperar(pg); ok("vaga: botão Voltar fecha e limpa o endereço", modal(pg).count() == 0 and "vaga=" not in pg.url, pg.url)
    pg.close()

    # 2. empresa: abrir, link direto, voltar
    pg = abrir(); pg.click("#nav >> text=Empresas"); esperar(pg)
    pg.locator("#m [data-e]").first.click(); esperar(pg); url = pg.url
    ok("empresa: endereço identifica a empresa", "empresa=" in url and modal(pg).count() == 1, url)
    titulo = titulo_modal(pg) if modal(pg).count() else None
    q = abrir(url); ok("empresa: link direto abre a mesma empresa", modal(q).count() == 1 and titulo_modal(q) == titulo, url); q.close()
    pg.go_back(); esperar(pg); ok("empresa: voltar fecha e fica em Empresas", modal(pg).count() == 0 and "aba=emp" in pg.url, pg.url)
    pg.close()

    # 3. filtro combinado: busca + dois filtros; o link reproduz; limpar desfaz
    pg = abrir(); pg.fill("#q", "analista"); esperar(pg)
    for campo in ("f_niv", "f_rg"):
        pg.click("#bf"); pg.wait_for_selector("#" + campo)
        valores = pg.eval_on_selector_all("#%s option" % campo, "o => o.map(x => x.value).filter(Boolean)")
        pg.select_option("#" + campo, valores[0]); pg.click("#sv"); esperar(pg)
    url, n, t = pg.url, contagem(pg), titulos(pg)
    ok("filtro: endereço leva busca e filtros", all(k in url for k in ("q=analista", "niv=", "rg=")), url)
    q = abrir(url)
    ok("filtro: link direto reproduz contagem, ordem e busca", (contagem(q), titulos(q), q.input_value("#q")) == (n, t, "analista"), (n, contagem(q))); q.close()
    pg.click("#nav >> text=Empresas"); esperar(pg); pg.go_back(); esperar(pg)
    ok("filtro: trocar de aba e voltar mantém os filtros", (contagem(pg), titulos(pg)) == (n, t), pg.url)
    pg.click("#bf"); pg.click("#sl"); esperar(pg); ok("filtro: Limpar tira do endereço", "niv=" not in pg.url and "rg=" not in pg.url, pg.url)
    pg.close()

    # 4. link velho ou errado não quebra a tela
    for h in ("#s:aba=vagas&vaga=0", "#s:aba=vagas&empresa=999999", "#s:aba=vagas&emp=nao-existe", "#s:aba=nao-existe"):
        antes = len(erros); q = abrir(BASE + h)
        ok("link inválido não quebra: " + h, len(erros) == antes and len(q.inner_text("#m")) > 20, erros[antes:]); q.close()

    ok("nenhum erro de JavaScript", not erros, erros[:3])
    nav.close()
srv.shutdown()
print("%d falha(s)" % len(falhas))
sys.exit(1 if falhas else 0)
