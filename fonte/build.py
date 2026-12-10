"""Gera o site estático da Lastro Consultoria Financeira.

Uso: python3 fonte/build.py <pasta-de-saída> [pages|claude]
"""
import sys, pathlib, html, json
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from conteudo import SOLUCOES, MATERIAIS

OUT = pathlib.Path(sys.argv[1])
MODO = sys.argv[2] if len(sys.argv) > 2 else "pages"
BASE_URL = "https://jejze4364.github.io/lastro-consultoria/"

from dados import DADOS, OBRIGATORIOS
from ilustracoes import HERO, ICONES, MONOGRAMA

D = DADOS
EMAIL = D["email"]
TEL = D["telefone"]
WHATS = D["whatsapp"]
ENDERECO = " — ".join(x for x in (D["endereco"], D["cidade"]) if x)
RAZAO = D["razao_social"]
FALTANDO = [k for k in OBRIGATORIOS if not D.get(k)]


def tel_href(t):
    return "tel:+55" + "".join(c for c in t if c.isdigit())


WHATS_BTN = '<a class="whats" href="https://wa.me/__W__" rel="noopener" aria-label="Conversar pelo WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.5-.2Z"/></svg></a>'.replace("__W__", WHATS) if WHATS else ""


def li(rotulo, valor):
    return f"<li><strong>{rotulo}</strong>{valor}</li>" if valor else ""


VERDE = "#1E3A34"
LOGO = """<svg viewBox="0 0 48 48" aria-hidden="true" fill="none">
<rect x="17" y="12" width="14" height="5" rx="1" fill="{c}"/>
<rect x="12" y="21" width="24" height="5" rx="1" fill="{c}"/>
<rect x="6" y="30" width="36" height="6" rx="1" fill="#A8895C"/>
</svg>"""

NAV = [
    ("index.html", "Início"),
    ("quem-somos.html", "Quem somos"),
    ("solucoes.html", "Soluções"),
    ("calculadora.html", "Calculadora"),
    ("materiais.html", "Materiais"),
]


def page(arquivo, titulo, descricao, corpo, ativo=None, prefix="", extra_head="", scripts=""):
    nav = "\n".join(
        f'<li><a href="{prefix}{href}"{" aria-current=\"page\"" if href == ativo else ""}>{rotulo}</a></li>'
        for href, rotulo in NAV
    )
    sol_footer = "\n".join(f'<li><a href="{prefix}solucoes/{s["slug"]}.html">{s["titulo"]}</a></li>' for s in SOLUCOES)
    restrita = f' · <a href="{prefix}interessados.html">Área restrita</a>' if MODO == "claude" else ""
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titulo)}</title>
<meta name="claude:search" content="Site institucional de uma consultoria financeira para pequenas e médias empresas, com páginas de soluções, calculadora do custo das dívidas, materiais educativos e formulário de diagnóstico. Visual sóbrio em verde-floresta, marfim e bronze. Site de consultoria de gestão financeira, reestruturação de dívidas e CFO compartilhado.">
<meta name="description" content="{html.escape(descricao)}">
<meta property="og:title" content="{html.escape(titulo)}">
<meta property="og:description" content="{html.escape(descricao)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{BASE_URL}assets/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="artifact-thumbnail" href="{prefix}assets/og.png">
<meta name="theme-color" content="{VERDE}">
<link rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{prefix}assets/fonts/newsreader-latin-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{prefix}assets/style.css">
{extra_head}
</head>
<body>
<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="site-header">
  <div class="container">
    <a class="brand" href="{prefix}index.html" aria-label="Lastro Consultoria Financeira, página inicial">
      {LOGO.format(c=VERDE)}
      <span class="brand-text"><span class="brand-name">LASTRO</span><span class="brand-sub">CONSULTORIA FINANCEIRA</span></span>
    </a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="menu">Menu</button>
    <nav class="nav" id="menu" aria-label="Principal">
      <ul>
        {nav}
        <li><a class="btn btn-primary" href="{prefix}contato.html">Agendar diagnóstico</a></li>
      </ul>
    </nav>
  </div>
</header>
<main id="conteudo">
{corpo}
</main>
<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <a class="brand" href="{prefix}index.html" aria-label="Lastro">
          {LOGO.format(c="#F5F1EA")}
          <span class="brand-text"><span class="brand-name">LASTRO</span><span class="brand-sub">CONSULTORIA FINANCEIRA</span></span>
        </a>
        <p style="margin-top:20px;max-width:30ch">Números que sustentam decisões.</p>
      </div>
      <div><h4>Soluções</h4><ul>{sol_footer}<li><a href="{prefix}calculadora.html">Calculadora de dívidas</a></li></ul></div>
      <div>
        <h4>Contato</h4>
        <ul>
          {f"<li>{ENDERECO}</li>" if ENDERECO else ""}
          {f'<li><a href="{tel_href(TEL)}">{TEL}</a></li>' if TEL else ""}
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          {f'<li><a href="{D["linkedin"]}" rel="noopener">LinkedIn</a></li>' if D["linkedin"] else ""}
        </ul>
      </div>
    </div>
    <div class="legal">
      <span>{RAZAO}{(" · CNPJ " + D["cnpj"]) if D["cnpj"] else ""}</span>
      <span><a href="{prefix}privacidade.html">Política de privacidade</a> · <a href="{prefix}termos.html">Termos de uso</a>{restrita}</span>
    </div>
    <p class="disclaimer" style="margin-top:18px;font-size:.8rem">A Lastro presta consultoria em gestão financeira. Não presta serviços jurídicos nem recomenda investimentos em valores mobiliários.</p>
  </div>
</footer>
{WHATS_BTN}
<script src="{prefix}assets/site.js" defer></script>{scripts}
</body>
</html>
"""
    destino = OUT / arquivo
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(doc, encoding="utf-8")


def cards(prefix=""):
    return "\n".join(
        f"""<a class="card" href="{prefix}solucoes/{s['slug']}.html"><span class="card-top">{ICONES.get(s['slug'], '')}<span class="num">{i:02d}</span></span><h3>{s['titulo']}</h3><p>{s['resumo']}</p><span class="more">Saiba mais →</span></a>"""
        for i, s in enumerate(SOLUCOES, 1)
    )


def materiais_cards(prefix=""):
    return "\n".join(
        f"""<a class="post" href="{prefix}materiais/{m['slug']}.html"><span class="tag">{m['tag']}</span><h3>{m['titulo']}</h3><p class="resumo">{m['resumo']}</p><span class="soon">{m['leitura']} de leitura →</span></a>"""
        for m in MATERIAIS
    )


NEWSLETTER = f"""<div class="newsletter" id="newsletter">
  <div>
    <h3 style="margin-bottom:.3em">Carta mensal</h3>
    <p style="margin:0">Um e-mail por mês com um indicador, uma ferramenta e um alerta para quem cuida do caixa.</p>
  </div>
  <form class="js-newsletter" data-email="{EMAIL}">
    <label class="skip" for="nl-email">E-mail</label>
    <input id="nl-email" type="email" name="email" placeholder="Seu e-mail" required>
    <button class="btn btn-primary" type="submit">Assinar</button>
  </form>
  <p class="nl-status form-status" role="status" aria-live="polite"></p>
</div>"""

CTA = """<section class="cta-final white">
  <div class="container">
    <span class="eyebrow">Próximo passo</span>
    <h2>Quanto custa não saber os seus números?</h2>
    <p>Uma conversa de 30 minutos para entender o momento da sua empresa e indicar por onde começar.</p>
    <div class="actions"><a class="btn btn-primary" href="{p}contato.html">Agendar diagnóstico</a><a class="btn btn-ghost" href="{p}calculadora.html">Usar a calculadora</a></div>
  </div>
</section>"""

METODO = """<ol class="steps">
  <li><h3>Diagnóstico</h3><p>Raio-X do caixa, das dívidas e das margens a partir dos dados reais.</p></li>
  <li><h3>Plano</h3><p>Prioridades em ordem de impacto, com cenários comparados e metas.</p></li>
  <li><h3>Execução</h3><p>Negociações, rotinas e ajustes conduzidos junto com a sua equipe.</p></li>
  <li><h3>Acompanhamento</h3><p>Indicadores mensais e caixa de 13 semanas para não perder o controle.</p></li>
</ol>"""


def home():
    corpo = f"""
<section class="hero">
  <div class="container hero-grid">
    <div>
    <span class="eyebrow">Consultoria financeira para PMEs</span>
    <h1>Caixa previsível, dívidas sob controle, decisões com base em números.</h1>
    <div class="rule"></div>
    <p class="lead">Ajudamos pequenas e médias empresas a entender para onde vai o dinheiro, reorganizar dívidas e ter um financeiro que apoia as decisões dos sócios.</p>
    <div class="actions">
      <a class="btn btn-primary" href="contato.html">Agendar diagnóstico</a>
      <a class="btn btn-ghost" href="calculadora.html">Calcular o custo das suas dívidas</a>
    </div>
    </div>
    <div class="hero-figure">{HERO}</div>
  </div>
</section>

<section class="band">
  <div class="container">
    <span class="eyebrow">Sinais de alerta</span>
    <h2>Algum destes parece familiar?</h2>
    <div class="dores">
      <div><h3>O faturamento cresce, o caixa não</h3><p>Vender mais exige mais capital de giro, e a margem some no caminho.</p></div>
      <div><h3>As parcelas tomaram conta</h3><p>Empréstimos e antecipações consomem uma fatia cada vez maior do que entra.</p></div>
      <div><h3>Os números chegam tarde</h3><p>O fechamento do mês sai quando as decisões já foram tomadas.</p></div>
      <div><h3>Ninguém sabe a margem real</h3><p>Preços definidos por intuição, sem saber quais produtos ou clientes dão lucro.</p></div>
    </div>
  </div>
</section>

<section>
  <div class="container">
    <span class="eyebrow">Soluções</span>
    <h2>Quatro frentes, um objetivo: caixa sob controle.</h2>
    <div class="grid-3 grid-4">{cards()}</div>
  </div>
</section>

<section class="white">
  <div class="container split">
    <div>
      <span class="eyebrow">Ferramenta</span>
      <h2>Quanto as suas dívidas custam de verdade?</h2>
      <p>Informe saldo, taxa e parcela de cada dívida. A calculadora mostra o custo anual equivalente, quanto do faturamento está comprometido e por onde começar a renegociar.</p>
      <div class="actions"><a class="btn btn-primary" href="calculadora.html">Abrir a calculadora</a></div>
    </div>
    <div class="mini-calc" aria-hidden="true">
      <div class="mini-row"><span>Capital de giro · 3,2% a.m.</span><b>45,9% a.a.</b></div>
      <div class="mini-row"><span>Cartão empresarial · 8,5% a.m.</span><b>166,2% a.a.</b></div>
      <div class="mini-row"><span>Financiamento · 1,4% a.m.</span><b>18,2% a.a.</b></div>
      <div class="mini-meter"><span style="width:22%"></span></div>
      <p class="sub">Exemplo ilustrativo: parcelas comprometem 22% do faturamento.</p>
    </div>
  </div>
</section>

<section class="band">
  <div class="container">
    <span class="eyebrow">Como trabalhamos</span>
    <h2>Do diagnóstico ao acompanhamento.</h2>
    {METODO}
  </div>
</section>

<section>
  <div class="container">
    <span class="eyebrow">Para quem</span>
    <h2>Feito para empresas que já cresceram, mas ainda decidem no escuro.</h2>
    <div class="segs">
      <article class="seg"><h3>PMEs em crescimento</h3><p>Faturamento entre R$ 2 milhões e R$ 50 milhões por ano, fundador ainda à frente das decisões e financeiro concentrado em planilhas.</p></article>
      <article class="seg"><h3>Empresas sob pressão</h3><p>Endividamento bancário relevante, parcelas acima de 15% do faturamento ou dificuldade recorrente para pagar fornecedores.</p></article>
      <article class="seg"><h3>Famílias empresárias</h3><p>Patrimônio que cresceu sem organização e precisa de números claros antes de decisões de sucessão ou venda.</p></article>
    </div>
  </div>
</section>

<section class="white">
  <div class="container">
    <span class="eyebrow">Materiais</span>
    <h2>Para quem cuida do caixa</h2>
    <div class="grid-posts">{materiais_cards()}</div>
    {NEWSLETTER}
  </div>
</section>
{CTA.format(p="")}
"""
    ld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService",'
          '"name":"Lastro Consultoria Financeira","description":"Consultoria financeira para pequenas e médias empresas: diagnóstico, reestruturação de dívidas e diretoria financeira compartilhada.",'
          f'"url":"{BASE_URL}","email":"{EMAIL}","areaServed":"BR"}}</script>')
    page("index.html", "Lastro Consultoria Financeira | Caixa, dívidas e gestão financeira para PMEs",
         "Consultoria financeira para pequenas e médias empresas: diagnóstico financeiro, reestruturação de dívidas, diretoria financeira compartilhada e organização patrimonial.",
         corpo, "index.html", extra_head=ld)


def equipe_html():
    if not D["equipe"]:
        return ""
    pessoas = "".join(
        f"""<article>{f'<div class="portrait foto"><img src="{p["foto"]}" alt="{p["nome"]}" loading="lazy"></div>' if p.get("foto") else f'<div class="portrait ilustrado">{MONOGRAMA}</div>'}
<h3>{p["nome"]}</h3><p class="oab">{" · ".join(x for x in (p.get("cargo"), p.get("registro")) if x)}</p>{f'<p>{p["bio"]}</p>' if p.get("bio") else ""}</article>"""
        for p in D["equipe"])
    return f"""<section class="white"><div class="container"><span class="eyebrow">Equipe</span><h2>Quem conduz o trabalho</h2><div class="equipe">{pessoas}</div></div></section>"""


def quem_somos():
    corpo = f"""
<section class="page-hero"><div class="container">
  <span class="eyebrow">Quem somos</span>
  <h1>Lastro é o que dá valor e sustentação.</h1>
  <p class="lead">A Lastro nasceu para dar a pequenas e médias empresas o que as grandes têm: números confiáveis, no tempo certo, para decidir com segurança.</p>
</div></section>
<section><div class="container split">
  <div><span class="eyebrow">Por que existimos</span><h2>Empresas boas quebram por falta de caixa, não de mercado.</h2></div>
  <div>
    <p>Muitas empresas têm produto, clientes e equipe, mas tomam decisões financeiras sem informação: aceitam a primeira proposta do banco, crescem consumindo capital de giro, definem preços sem conhecer a margem.</p>
    <p>Nosso trabalho é transformar extratos, planilhas e relatórios em uma visão clara do negócio, e acompanhar os sócios na execução do que precisa mudar.</p>
  </div>
</div></section>
<section class="band"><div class="container">
  <span class="eyebrow">Princípios</span><h2>Como trabalhamos</h2>
  <ol class="steps">
    <li><h3>Números reais</h3><p>Partimos dos dados da empresa, não de estimativas genéricas.</p></li>
    <li><h3>Prioridade</h3><p>Atacamos primeiro o que mais pesa no caixa.</p></li>
    <li><h3>Transparência</h3><p>Escopo, prazos e entregáveis definidos por escrito.</p></li>
    <li><h3>Trabalho em rede</h3><p>Atuamos junto com o contador e o advogado de confiança do cliente.</p></li>
  </ol>
</div></section>
{equipe_html()}
{CTA.format(p="")}
"""
    page("quem-somos.html", "Quem somos | Lastro Consultoria Financeira", "Conheça a Lastro e a forma como trabalhamos.", corpo, "quem-somos.html")


def solucoes_index():
    corpo = f"""
<section class="page-hero"><div class="container">
  <span class="eyebrow">Soluções</span><h1>Quatro frentes, um objetivo: caixa sob controle.</h1>
  <p class="lead">Cada trabalho começa com um diagnóstico e termina com indicadores que você acompanha sozinho.</p>
</div></section>
<section><div class="container"><div class="grid-3 grid-4" style="margin-top:0">{cards()}</div></div></section>
<section class="band"><div class="container"><span class="eyebrow">Método</span><h2>Do diagnóstico ao acompanhamento.</h2>{METODO}</div></section>
{CTA.format(p="")}
"""
    page("solucoes.html", "Soluções | Lastro Consultoria Financeira", "Diagnóstico financeiro, reestruturação de dívidas, diretoria financeira compartilhada e organização patrimonial.", corpo, "solucoes.html")


def solucao(s):
    como = "".join(f"<li>{x}</li>" for x in s["como"])
    ent = "".join(f"<li>{x}</li>" for x in s["entregaveis"])
    faq = "".join(f"<details><summary>{q}</summary><p>{r}</p></details>" for q, r in s["faq"])
    outras = "".join(f'<li><a href="{o["slug"]}.html">{o["titulo"]}</a></li>' for o in SOLUCOES if o is not s)
    corpo = f"""
<section class="page-hero"><div class="container">
  <span class="eyebrow"><a href="../solucoes.html" style="color:inherit;text-decoration:none">Soluções</a></span>
  <h1>{s['titulo']}</h1><p class="lead">{s['resumo']}</p>
</div></section>
<section><div class="container layout">
  <div class="prose">
    <h2 style="margin-top:0">O problema</h2><p>{s['problema']}</p>
    <h2>Como fazemos</h2><ul>{como}</ul>
    <h2>O que você recebe</h2><ul>{ent}</ul>
    <p><strong>Prazo:</strong> {s['prazo']}.</p>
    <h2>Para quem</h2><p>{s['para']}</p>
    <h2>Perguntas frequentes</h2>{faq}
    <div class="actions"><a class="btn btn-primary" href="../contato.html">Agendar diagnóstico</a></div>
  </div>
  <aside class="aside"><h3>Outras soluções</h3><ul>{outras}</ul>
    <a class="btn btn-ghost" href="../calculadora.html" style="width:100%;text-align:center">Calculadora de dívidas</a></aside>
</div></section>
"""
    page(f"solucoes/{s['slug']}.html", f"{s['titulo']} | Lastro Consultoria Financeira", s["resumo"], corpo, "solucoes.html", prefix="../")


def calculadora():
    corpo = """
<section class="page-hero"><div class="container">
  <span class="eyebrow">Ferramenta</span>
  <h1>Calculadora do custo das dívidas</h1>
  <p class="lead">Informe cada dívida da empresa. Os resultados aparecem na hora e ficam salvos só neste navegador.</p>
</div></section>
<section style="padding-top:48px"><div class="container">
  <div class="calc">
    <div class="calc-in">
      <div class="form-grid">
        <div><label for="fat">Faturamento mensal médio (R$)</label><input id="fat" inputmode="decimal" placeholder="Ex.: 400.000"></div>
        <div><label for="ger">Geração de caixa mensal antes das dívidas (R$)</label><input id="ger" inputmode="decimal" placeholder="Ex.: 60.000"></div>
      </div>
      <div class="tabela-wrap"><table class="tabela calc-tab" id="dividas">
        <thead><tr><th>Credor / modalidade</th><th>Saldo (R$)</th><th>Taxa (% a.m.)</th><th>Parcela (R$)</th><th></th></tr></thead>
        <tbody></tbody>
      </table></div>
      <div class="actions" style="margin-top:16px">
        <button class="btn btn-ghost" type="button" id="add">+ Adicionar dívida</button>
        <button class="btn btn-ghost" type="button" id="exemplo">Carregar exemplo</button>
        <button class="btn btn-ghost" type="button" id="limpar">Limpar</button>
      </div>
    </div>
    <aside class="calc-out" aria-live="polite">
      <div class="kpi"><span id="r-total">R$ 0</span>Dívida total</div>
      <div class="kpi"><span id="r-parc">R$ 0</span>Parcelas por mês</div>
      <div class="kpi"><span id="r-taxa">0,00% a.m.</span>Taxa média ponderada<small id="r-taxa-a">0,0% ao ano</small></div>
      <div class="kpi"><span id="r-juros">R$ 0</span>Juros estimados no próximo mês</div>
      <div class="kpi"><span id="r-comp">—</span>Faturamento comprometido com parcelas
        <div class="mini-meter"><span id="r-barra" style="width:0%"></span></div><small id="r-comp-txt"></small></div>
      <div class="kpi"><span id="r-folga">—</span>Folga de caixa após as parcelas</div>
    </aside>
  </div>
  <div class="prior">
    <h2>Por onde começar</h2>
    <p class="sub">Dívidas ordenadas da mais cara para a mais barata. Em geral, vale priorizar a quitação ou a troca das primeiras.</p>
    <ol id="prior"></ol>
  </div>
  <p class="form-note">Cálculo simplificado e ilustrativo: taxa anual equivalente = (1 + taxa mensal)^12 − 1; juros do mês = saldo × taxa mensal. Não considera IOF, tarifas, seguros nem indexadores. Os dados não saem do seu navegador.</p>
</div></section>
""" + CTA.format(p="")
    page("calculadora.html", "Calculadora do custo das dívidas | Lastro", "Calcule o custo anual equivalente das dívidas da empresa e quanto do faturamento está comprometido com parcelas.",
         corpo, "calculadora.html", scripts='\n<script src="assets/calculadora.js" defer></script>')


def materiais_index():
    corpo = f"""
<section class="page-hero"><div class="container">
  <span class="eyebrow">Materiais</span><h1>Para quem cuida do caixa.</h1>
  <p class="lead">Guias práticos para entender e acompanhar os números da empresa.</p>
</div></section>
<section><div class="container"><div class="grid-posts" style="margin-top:0">{materiais_cards()}</div>{NEWSLETTER}</div></section>
"""
    page("materiais.html", "Materiais | Lastro Consultoria Financeira", "Guias práticos sobre caixa, dívidas e indicadores financeiros.", corpo, "materiais.html")


def material(m):
    outros = "".join(f'<li><a href="{o["slug"]}.html">{o["titulo"]}</a></li>' for o in MATERIAIS if o is not m)
    corpo = f"""
<section class="page-hero"><div class="container">
  <span class="eyebrow"><a href="../materiais.html" style="color:inherit;text-decoration:none">Materiais</a> · {m['tag']}</span>
  <h1>{m['titulo']}</h1><p class="lead">{m['resumo']}</p><p class="meta">Lastro Consultoria Financeira · {m['leitura']} de leitura</p>
</div></section>
<section><div class="container layout">
  <article class="prose artigo">{m['corpo']}
    <div class="nota">Conteúdo educativo. Cada empresa tem particularidades; use os números como ponto de partida para a sua análise.</div>
  </article>
  <aside class="aside"><h3>Outros materiais</h3><ul>{outros}</ul>
    <a class="btn btn-primary" href="../calculadora.html" style="width:100%;text-align:center;margin-bottom:10px">Calculadora de dívidas</a>
    <a class="btn btn-ghost" href="../contato.html" style="width:100%;text-align:center">Agendar diagnóstico</a></aside>
</div></section>
"""
    page(f"materiais/{m['slug']}.html", f"{m['titulo']} | Lastro", m["resumo"], corpo, "materiais.html", prefix="../")


def contato():
    opcoes = "".join(f"<option>{s['titulo']}</option>" for s in SOLUCOES)
    corpo = f"""
<section class="page-hero"><div class="container">
  <span class="eyebrow">Diagnóstico</span><h1>Vamos olhar os seus números?</h1>
  <p class="lead">Conte um pouco sobre a empresa. Retornamos em até um dia útil para marcar uma conversa de 30 minutos.</p>
</div></section>
<section><div class="container layout">
  <form class="js-contact" data-email="{EMAIL}" novalidate>
    <div class="form-grid">
      <div><label for="nome">Nome</label><input id="nome" name="nome" autocomplete="name" required></div>
      <div><label for="empresa">Empresa</label><input id="empresa" name="empresa" autocomplete="organization" required></div>
      <div><label for="email">E-mail</label><input id="email" name="email" type="email" autocomplete="email" required></div>
      <div><label for="telefone">Telefone</label><input id="telefone" name="telefone" type="tel" autocomplete="tel" required></div>
      <div><label for="perfil">Faturamento anual</label>
        <select id="perfil" name="perfil" required><option value="">Selecione</option><option>Até R$ 2 milhões</option><option>R$ 2 a 10 milhões</option><option>R$ 10 a 50 milhões</option><option>Acima de R$ 50 milhões</option><option>Família / patrimônio</option></select></div>
      <div><label for="area">Solução de interesse</label><select id="area" name="area"><option value="">Ainda não sei</option>{opcoes}</select></div>
      <div><label for="preferencia">Como prefere ser contatado?</label><select id="preferencia" name="preferencia" required><option>WhatsApp</option><option>Telefone</option><option>E-mail</option></select></div>
      <div><label for="horario">Melhor horário</label><select id="horario" name="horario"><option>Qualquer horário comercial</option><option>Manhã (9h às 12h)</option><option>Tarde (12h às 18h)</option></select></div>
      <div class="full"><label for="assunto">O que mais preocupa hoje?</label>
        <textarea id="assunto" name="assunto" maxlength="300" required></textarea><div class="counter"><span class="js-count">0</span>/300</div></div>
      <div class="full"><label class="check"><input type="checkbox" name="newsletter"> Quero receber a carta mensal por e-mail.</label></div>
      <div class="full"><label class="check"><input type="checkbox" name="whatsapp"> Aceito receber conteúdos pelo WhatsApp. Posso cancelar respondendo "sair".</label></div>
      <div class="full"><label class="check"><input type="checkbox" name="aceite" required> Li e concordo com a <a href="privacidade.html">política de privacidade</a>.</label></div>
      <div class="full"><button class="btn btn-primary" type="submit">Enviar</button>
        <p class="form-status" role="status" aria-live="polite"></p>
        <p class="form-note">Seus dados são usados apenas para retornar o contato e tratados com sigilo.</p></div>
    </div>
  </form>
  <aside><ul class="contact-list">
    {li("WhatsApp", (f'<a href="https://wa.me/{WHATS}" rel="noopener">Enviar mensagem</a>') if WHATS else "")}
    {li("Telefone", (f'<a href="{tel_href(TEL)}">{TEL}</a>') if TEL else "")}
    {li("E-mail", f'<a href="mailto:{EMAIL}">{EMAIL}</a>')}
    {li("Endereço", ENDERECO)}
    {li("Atendimento", D["atendimento"])}
  </ul>
  <div class="nota" style="margin-top:24px"><strong>Para a conversa render mais:</strong> tenha à mão a lista de dívidas (credor, saldo, parcela) e o faturamento dos últimos meses.</div></aside>
</div></section>
<section class="white"><div class="container prose">
  <span class="eyebrow">Perguntas frequentes</span><h2 style="margin-top:0">Antes da primeira conversa</h2>
  <details><summary>Como funciona a primeira conversa?</summary><p>São cerca de 30 minutos, online ou presenciais, para entender o momento da empresa. Ao final, dizemos se e como podemos ajudar e, se fizer sentido, enviamos uma proposta com escopo, prazo e valor.</p></details>
  <details><summary>Meus dados ficam protegidos?</summary><p>Sim. Assinamos termo de confidencialidade antes de receber qualquer informação financeira, e os dados seguem a Lei Geral de Proteção de Dados.</p></details>
  <details><summary>Vocês trabalham com o meu contador?</summary><p>Sim, e recomendamos. O contador cuida das obrigações fiscais; nós usamos os números para apoiar a gestão e as decisões.</p></details>
  <details><summary>Atendem empresas de outras cidades?</summary><p>Sim. A maior parte do trabalho é feita a distância, com reuniões online.</p></details>
</div></section>
"""
    page("contato.html", "Agendar diagnóstico | Lastro Consultoria Financeira", "Agende uma conversa para entender o momento financeiro da sua empresa.", corpo)


def legal(arquivo, titulo, blocos):
    corpo = f"""<section class="page-hero"><div class="container"><h1>{titulo}</h1><p class="lead">Última atualização: {D["atualizacao_politicas"]}.</p></div></section>
<section><div class="container prose">{"".join(f"<h2>{h}</h2><p>{t}</p>" for h, t in blocos)}</div></section>"""
    page(arquivo, f"{titulo} | Lastro", titulo, corpo)


def legais():
    legal("privacidade.html", "Política de privacidade", [
        ("Quem somos", f"{RAZAO}" + (f", CNPJ {D['cnpj']}," if D["cnpj"] else "") + " é a controladora dos dados pessoais coletados por este site."),
        ("Dados coletados", "Nome, empresa, e-mail, telefone, faixa de faturamento e a mensagem informada nos formulários. A calculadora de dívidas não envia dados: os valores ficam apenas no seu navegador."),
        ("Finalidade", "Responder ao contato, agendar conversas e, quando autorizado, enviar a carta mensal por e-mail e conteúdos pelo WhatsApp."),
        ("Base legal", "Consentimento, para comunicações; e procedimentos preliminares a contrato, para o atendimento solicitado (Lei 13.709/2018, art. 7º, I e V)."),
        ("Compartilhamento", "Não vendemos dados. Usamos prestadores necessários à operação (hospedagem, e-mail, planilhas), sob obrigação de confidencialidade."),
        ("Seus direitos", f"Acesso, correção, exclusão e revogação do consentimento pelo e-mail {EMAIL}."),
        ("Encarregado de dados", D["encarregado"] or f"Contato pelo e-mail {EMAIL}."),
    ])
    legal("termos.html", "Termos de uso", [
        ("Caráter informativo", "Os materiais e a calculadora têm finalidade educativa e não constituem recomendação individual. Decisões devem considerar a situação específica de cada empresa."),
        ("Escopo da Lastro", "A Lastro presta consultoria em gestão financeira. Não presta serviços jurídicos, não realiza escrituração contábil e não recomenda investimentos em valores mobiliários."),
        ("Propriedade intelectual", "Textos, marca e ferramentas pertencem à Lastro e não podem ser reproduzidos sem autorização."),
    ])


def pagina_404():
    corpo = """<section class="page-hero" style="border:0;min-height:50vh"><div class="container"><span class="eyebrow">Erro 404</span><h1>Página não encontrada.</h1><p class="lead">O endereço pode ter mudado.</p><div class="actions"><a class="btn btn-primary" href="index.html">Voltar ao início</a></div></div></section>"""
    page("404.html", "Página não encontrada | Lastro", "Página não encontrada.", corpo,
         extra_head=(f'<base href="{BASE_URL}">' if MODO == "pages" else "") + '<meta name="robots" content="noindex">')


def painel():
    corpo = (pathlib.Path(__file__).parent / "painel.html").read_text(encoding="utf-8")
    page("interessados.html", "Interessados | Lastro", "Painel interno.", corpo,
         extra_head='<meta name="robots" content="noindex, nofollow">', scripts='\n<script src="assets/admin.js" defer></script>')


def extras():
    (OUT / "assets").mkdir(parents=True, exist_ok=True)
    corpo_logo = LOGO.format(c=VERDE).split(">", 1)[1].replace("</svg>", "")
    (OUT / "assets" / "favicon.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48"><rect width="48" height="48" fill="#F5F1EA"/>{corpo_logo}</svg>', encoding="utf-8")
    if MODO == "pages":
        urls = ["", "quem-somos.html", "solucoes.html", "calculadora.html", "materiais.html", "contato.html", "privacidade.html", "termos.html"]
        urls += [f"solucoes/{s['slug']}.html" for s in SOLUCOES] + [f"materiais/{m['slug']}.html" for m in MATERIAIS]
        (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                         + "".join(f"<url><loc>{BASE_URL}{u}</loc></url>" for u in urls) + "</urlset>\n", encoding="utf-8")
        (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE_URL}sitemap.xml\n", encoding="utf-8")


home(); quem_somos(); solucoes_index()
for s in SOLUCOES:
    solucao(s)
calculadora(); materiais_index()
for m in MATERIAIS:
    material(m)
contato(); legais(); pagina_404(); extras()
if MODO == "claude":
    painel()
print("ok", len(list(OUT.glob("**/*.html"))), "páginas")
if FALTANDO:
    print("ATENÇÃO — preencha em fonte/dados.py antes de divulgar:", ", ".join(FALTANDO))
