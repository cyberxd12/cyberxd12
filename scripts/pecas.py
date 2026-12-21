"""Peças animadas do README no tema de aeroporto: placas, cartões, esteira e rodapé."""

import textwrap
from html import escape

AMARELO, PRETO, FUNDO, PLACA, PAPEL, CINZA = (
    "#FFC72C", "#111111", "#17181A", "#26282B", "#F4F1E8", "#5C5A54",
)
FONTE = '"Segoe UI", system-ui, -apple-system, sans-serif'
MONO = 'ui-monospace, SFMono-Regular, Consolas, "Liberation Mono", monospace'

TECNOLOGIAS = [
    "Python", "Java", "JavaScript", "C", "HTML", "CSS",
    "APIs REST", "Requests", "OAuth", "PyAutoGUI", "Mss",
]

# Projetos publicados: arquivo, nome, descrição e endereço exibido no cartão.
# Os links clicáveis ficam no README.md.
SITES = [
    ("portfolio", "Portfólio", "Minha experiência, formação e projetos selecionados.",
     "cyberxd12.github.io"),
    ("noter", "NOTER", "Gestão de contas e planilhas, com relatórios em Excel e PDF. Tem modo demonstração.",
     "noter-ashy-five.vercel.app"),
    ("visions", "Visions", "Leitor de código de barras e QR Code que funciona no navegador.",
     "vision-five-eta.vercel.app"),
]


def svg(largura, altura, titulo, estilo, corpo):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largura} {altura}" role="img" aria-labelledby="t">
<title id="t">{escape(titulo)}</title>
<style>
text {{ font-family: {FONTE} }}
{estilo}
@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important }} }}
</style>
{corpo}
</svg>
"""


def placa(titulo, largura=860):
    """Placa de sinalização com a seta em movimento."""
    estilo = """.seta { animation: seta 2.4s ease-in-out infinite }
@keyframes seta { 0%, 60%, 100% { transform: none } 30% { transform: translateX(9px) } }"""
    corpo = f"""<rect width="{largura}" height="64" rx="8" fill="{FUNDO}"/>
<rect width="72" height="64" rx="8" fill="{AMARELO}"/>
<path class="seta" d="M18 32h26M33 20l12 12-12 12" fill="none" stroke="{PRETO}" stroke-width="5"/>
<text x="94" y="41" fill="{PAPEL}" font-size="26" font-weight="600">{escape(titulo)}</text>"""
    return svg(largura, 64, titulo, estilo, corpo)


def codigo_de_barras(nome, x, y, largura, altura):
    partes, posicao, i = [], x, 0
    while posicao < x + largura - 5:
        valor = ord(nome[i % len(nome)]) + i
        barra = 1 + valor % 4
        partes.append(f'<rect x="{posicao}" y="{y}" width="{barra}" height="{altura}"/>')
        posicao += barra + 2 + valor % 3
        i += 1
    return "".join(partes)


def cartao(repo, indice):
    """Cartão de embarque de um projeto, com o leitor passando pelo código de barras."""
    descricao = textwrap.wrap(" ".join(repo["description"].split()), 66)
    if len(descricao) > 2:
        descricao = [descricao[0], textwrap.shorten(" ".join(descricao[1:]), 64, placeholder="…")]
    ano, mes, dia = repo["pushed_at"][:10].split("-")
    linhas = "".join(
        f'<text x="32" y="{86 + i * 25}" fill="{CINZA}" font-size="18">{escape(linha)}</text>'
        for i, linha in enumerate(descricao)
    )
    estilo = f""".leitor {{ animation: leitor 5s {indice * 0.6:.1f}s ease-in-out infinite }}
@keyframes leitor {{ 0% {{ transform: none; opacity: 0 }} 5% {{ opacity: 1 }} 30% {{ transform: translateX(196px); opacity: 1 }} 35%, 100% {{ transform: translateX(196px); opacity: 0 }} }}"""
    corpo = f"""<rect width="860" height="136" rx="10" fill="{PAPEL}"/>
<path d="M600 0H850a10 10 0 0 1 10 10V126a10 10 0 0 1-10 10H600z" fill="{AMARELO}"/>
<path d="M600 8V130" stroke="{PRETO}" stroke-width="2" stroke-dasharray="5 6"/>
<text x="32" y="50" fill="{PRETO}" font-size="27" font-weight="700">{escape(repo["name"])}</text>
{linhas}
<text x="632" y="40" fill="{PRETO}" font-size="20" font-weight="700">{escape(repo["language"] or "Projeto")}</text>
<text x="828" y="40" fill="{PRETO}" font-size="17" text-anchor="end">{dia}/{mes}/{ano}</text>
<g fill="{PRETO}">{codigo_de_barras(repo["name"], 632, 58, 196, 54)}</g>
<rect class="leitor" x="630" y="52" width="3" height="66" fill="#D7263D" opacity="0"/>"""
    return svg(860, 148, f"{repo['name']}: {repo['description']}", estilo, corpo)


def cartao_site(nome, descricao, endereco, indice):
    """Cartão de um projeto publicado, com a luz de "no ar" piscando."""
    linhas = "".join(
        f'<text x="32" y="{86 + i * 25}" fill="{CINZA}" font-size="18">{escape(linha)}</text>'
        for i, linha in enumerate(textwrap.wrap(descricao, 62))
    )
    estilo = f""".onda {{ transform-box: fill-box; transform-origin: center; animation: onda 2.4s {indice * 0.4:.1f}s ease-out infinite }}
.seta {{ animation: seta 2.4s {indice * 0.4:.1f}s ease-in-out infinite }}
@keyframes onda {{ 0% {{ transform: scale(1); opacity: .8 }} 70%, 100% {{ transform: scale(3); opacity: 0 }} }}
@keyframes seta {{ 0%, 60%, 100% {{ transform: none }} 30% {{ transform: translateX(8px) }} }}"""
    corpo = f"""<rect width="860" height="136" rx="10" fill="{PAPEL}"/>
<path d="M600 0H850a10 10 0 0 1 10 10V126a10 10 0 0 1-10 10H600z" fill="{PLACA}"/>
<path d="M600 8V130" stroke="{PAPEL}" stroke-width="2" stroke-dasharray="5 6"/>
<text x="32" y="50" fill="{PRETO}" font-size="27" font-weight="700">{escape(nome)}</text>
{linhas}
<circle class="onda" cx="640" cy="45" r="6" fill="#4CC38A" opacity="0"/>
<circle cx="640" cy="45" r="6" fill="#4CC38A"/>
<text x="660" y="52" fill="{PAPEL}" font-size="20" font-weight="700">No ar</text>
<path class="seta" d="M784 45h30M803 33l12 12-12 12" fill="none" stroke="{AMARELO}" stroke-width="5"/>
<text x="632" y="102" fill="{AMARELO}" font-size="15">{escape(endereco)}</text>"""
    return svg(860, 148, f"{nome}: {descricao}", estilo, corpo)


def esteira():
    """Esteira de bagagens em que cada mala é uma tecnologia."""
    partes, x = [], 0
    for i, nome in enumerate(TECNOLOGIAS):
        largura = 48 + len(nome) * 12
        cor, letra = ((AMARELO, PRETO), (PAPEL, PRETO), ("#3E5C76", PAPEL))[i % 3]
        meio = x + largura / 2
        partes.append(
            f'<path d="M{meio - 15} 36V24h30v12" fill="none" stroke="#8B8D90" stroke-width="4"/>'
            f'<rect x="{x}" y="36" width="{largura}" height="60" rx="8" fill="{cor}"/>'
            f'<path d="M{x + 12} 36v60M{x + largura - 12} 36v60" stroke="{PRETO}" stroke-opacity=".25" stroke-width="2"/>'
            f'<text x="{meio}" y="73" fill="{letra}" font-size="20" font-weight="600" text-anchor="middle">{escape(nome)}</text>'
        )
        x += largura + 28
    malas = "".join(partes)
    estilo = f""".malas {{ animation: malas 32s linear infinite }}
.borracha {{ animation: borracha {32 * 40 / x:.3f}s linear infinite }}
@keyframes malas {{ to {{ transform: translateX(-{x}px) }} }}
@keyframes borracha {{ to {{ transform: translateX(-40px) }} }}"""
    riscos = "".join(f"M{n} 96l-10 22" for n in range(0, 941, 40))
    corpo = f"""<clipPath id="c"><rect width="860" height="132" rx="10"/></clipPath>
<g clip-path="url(#c)">
<rect width="860" height="132" fill="{FUNDO}"/>
<rect y="96" width="860" height="22" fill="{PLACA}"/>
<path class="borracha" d="{riscos}" stroke="#4A4D51" stroke-width="2"/>
<g class="malas">{malas}<g transform="translate({x} 0)">{malas}</g></g>
<rect y="118" width="860" height="14" fill="{AMARELO}"/>
</g>"""
    return svg(860, 132, "Tecnologias: " + ", ".join(TECNOLOGIAS), estilo, corpo)


def rodape():
    """Avião decolando sobre a pista."""
    estilo = """.aviao { animation: voo 9s infinite }
.pista { animation: pista .8s linear infinite }
@keyframes voo {
  0% { transform: translate(-160px, 0); animation-timing-function: cubic-bezier(.5, 0, .9, .7) }
  50% { transform: translate(400px, 0); animation-timing-function: linear }
  58% { transform: translate(500px, -12px) rotate(-11deg) }
  85%, 100% { transform: translate(960px, -125px) rotate(-14deg) }
}"""
    luzes = "".join(
        f'<circle class="luz" style="animation-delay:{i * 0.08:.2f}s" cx="{20 + i * 41}" cy="148" r="3" fill="{AMARELO}"/>'
        for i in range(21)
    )
    estilo = estilo.replace(".pista { animation: pista .8s linear infinite }",
                            ".luz { animation: luz 1.8s infinite }\n@keyframes luz { 0%, 30%, 100% { opacity: .3 } 10% { opacity: 1 } }")
    corpo = f"""<clipPath id="c"><rect width="860" height="170" rx="10"/></clipPath>
<g clip-path="url(#c)">
<rect width="860" height="170" fill="{FUNDO}"/>
<text x="32" y="46" fill="{PAPEL}" font-size="22" font-weight="600">Próximo destino: back-end</text>
<text x="32" y="74" fill="{AMARELO}" font-size="18">estágio ou vaga júnior</text>
<rect y="134" width="860" height="36" fill="{PLACA}"/>
{luzes}
<g class="aviao"><g transform="translate(0 92)">
<path d="M8 4L0-20h13l17 20h74c14 0 24 7 24 13s-10 11-24 11H34C20 24 12 16 8 4z" fill="{PAPEL}"/>
<path d="M52 14h30L54 34H42z" fill="{AMARELO}"/>
<path d="M36 8h60" stroke="{FUNDO}" stroke-width="4" stroke-dasharray="4 5"/>
<path d="M108 5h9l5 5h-14z" fill="{FUNDO}"/>
<circle cx="46" cy="36" r="5" fill="#8B8D90"/><circle cx="106" cy="36" r="5" fill="#8B8D90"/>
<path d="M46 24v10M106 22v12" stroke="#8B8D90" stroke-width="2"/>
</g></g>
</g>"""
    return svg(860, 170, "Próximo destino: estágio ou vaga júnior em back-end", estilo, corpo)


def gerar_pecas(repos):
    pecas = {
        "placa-sobre.svg": placa("Sobre mim"),
        "placa-no-ar.svg": placa("Projetos no ar"),
        "placa-projetos.svg": placa("Projetos recentes"),
        "placa-tecnologias.svg": placa("Tecnologias"),
        "placa-contato.svg": placa("Contato"),
        "botao-linkedin.svg": placa("LinkedIn", 420),
        "botao-email.svg": placa("Enviar e-mail", 420),
        "esteira.svg": esteira(),
        "rodape.svg": rodape(),
    }
    for i, (arquivo, nome, descricao, endereco) in enumerate(SITES):
        pecas[f"site-{arquivo}.svg"] = cartao_site(nome, descricao, endereco, i)
    for i, repo in enumerate(repos, 1):
        pecas[f"cartao-{i}.svg"] = cartao(repo, i - 1)
    return pecas
