"""Desenha o painel de aeroporto do perfil (SVG), alternando entre projetos e apresentação."""

from html import escape

AMARELO, PRETO, FUNDO, PLACA, LETRA = "#FFC72C", "#111111", "#17181A", "#26282B", "#F4F1E8"
COLUNAS, LINHAS = 40, 6
PASSO_X, PASSO_Y, MARGEM, TOPO = 19.5, 40, 40, 168

SOBRE = [
    "BACK-END E AUTOMAÇÃO DE PROCESSOS",
    "PYTHON  JAVA  JAVASCRIPT  C",
    "APIS REST  OAUTH  PYAUTOGUI",
    "SENAI   ANÁLISE E DESENV. DE SISTEMAS",
    "UNIFAN  ENGENHARIA DE SOFTWARE",
    "DISPONÍVEL PARA ESTÁGIO OU JÚNIOR",
]


def encurtar(nome, limite):
    """Corta o nome em palavras inteiras, sem terminar em preposição."""
    palavras = nome.replace("-", " ").upper().split()
    while len(palavras) > 1 and (
        len(" ".join(palavras)) > limite or palavras[-1] in {"DE", "DO", "DA", "COM", "E"}
    ):
        palavras.pop()
    return " ".join(palavras)[:limite]


def linha_projeto(repo):
    _, mes, dia = repo["pushed_at"][:10].split("-")
    linguagem = (repo["language"] or "").upper()[:10]
    return f"{encurtar(repo['name'], 22):<23}{linguagem:<12}{dia}/{mes}"


def desenhar_placas(projetos):
    frente = [linha_projeto(r) for r in projetos[:LINHAS]]
    frente += [""] * (LINHAS - len(frente))
    partes = []
    for i in range(LINHAS):
        a, b = frente[i].ljust(COLUNAS), SOBRE[i].ljust(COLUNAS)
        for j in range(COLUNAS):
            x, y = MARGEM + j * PASSO_X, TOPO + i * PASSO_Y
            partes.append(f'<rect x="{x}" y="{y}" width="18" height="34" rx="2" fill="{PLACA}"/>')
            atraso = f"{j * 0.04 + i * 0.18:.2f}s"
            for classe, letra in (("a", a[j]), ("b", b[j])):
                if letra != " ":
                    partes.append(
                        f'<text class="{classe}" style="animation-delay:{atraso}" '
                        f'x="{x + 9}" y="{y + 24}">{escape(letra)}</text>'
                    )
        meio = TOPO + i * PASSO_Y + 17
        partes.append(f'<path d="M{MARGEM} {meio}h{COLUNAS * PASSO_X - 1.5}" stroke="{FUNDO}" stroke-width="1.5"/>')
    return "".join(partes)


def gerar_painel(projetos):
    coluna = lambda n: MARGEM + n * PASSO_X
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 440" role="img" aria-labelledby="t">
<title id="t">Luiz Felipe, back-end e automação. Painel com os projetos recentes.</title>
<style>
text {{ font: 600 19px ui-monospace, SFMono-Regular, Consolas, "Liberation Mono", monospace; fill: {LETRA}; text-anchor: middle }}
.placa {{ font: 700 40px "Segoe UI", system-ui, -apple-system, sans-serif; fill: {PRETO}; text-anchor: start }}
.legenda {{ font: 500 17px "Segoe UI", system-ui, -apple-system, sans-serif; fill: {PRETO}; text-anchor: end }}
.rotulo {{ font: 500 15px "Segoe UI", system-ui, -apple-system, sans-serif; fill: {AMARELO}; text-anchor: start }}
.a, .b {{ transform-box: fill-box; transform-origin: center }}
.a {{ animation: frente 16s both infinite }}
.b {{ transform: scaleY(0); animation: verso 16s both infinite }}
@keyframes frente {{ 0% {{ transform: scaleY(0) }} 1.5%, 55% {{ transform: none }} 56.5%, 100% {{ transform: scaleY(0) }} }}
@keyframes verso {{ 0%, 56.5% {{ transform: scaleY(0) }} 58%, 98.5% {{ transform: none }} 100% {{ transform: scaleY(0) }} }}
@media (prefers-reduced-motion: reduce) {{ .a, .b {{ animation: none }} }}
</style>
<clipPath id="c"><rect width="860" height="440" rx="10"/></clipPath>
<g clip-path="url(#c)">
<rect width="860" height="440" fill="{FUNDO}"/>
<rect width="860" height="104" fill="{AMARELO}"/>
<path d="M40 52h34M60 37l15 15-15 15" fill="none" stroke="{PRETO}" stroke-width="7"/>
<text class="placa" x="96" y="66">Luiz Felipe</text>
<text class="legenda" x="820" y="48">Back-end e automação</text>
<text class="legenda" x="820" y="73">github.com/cyberxd12</text>
<text class="rotulo a" x="{coluna(0)}" y="146">Projeto</text>
<text class="rotulo a" x="{coluna(23)}" y="146">Linguagem</text>
<text class="rotulo a" x="{coluna(35)}" y="146">Último push</text>
<text class="rotulo b" x="{coluna(0)}" y="146">Sobre mim</text>
{desenhar_placas(projetos)}
</g>
</svg>
"""
