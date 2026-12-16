"""Atualiza as imagens animadas e os projetos recentes do README com dados da API do GitHub."""

import json
import os
import re
import urllib.request
from html import escape
from pathlib import Path

from painel import gerar_painel
from pecas import gerar_pecas

USUARIO = "cyberxd12"
QUANTIDADE = 5
RAIZ = Path(__file__).resolve().parent.parent
README = RAIZ / "README.md"
ASSETS = RAIZ / "assets"
INICIO = "<!-- PROJETOS:INICIO -->"
FIM = "<!-- PROJETOS:FIM -->"

# Repositórios cujo nome começa com um destes termos não aparecem na lista.
IGNORAR = re.compile(r"^(aula|atividade|execicios|git-apps|html$|node-workshop)", re.IGNORECASE)


def buscar_repositorios():
    url = f"https://api.github.com/users/{USUARIO}/repos?per_page=100&sort=pushed"
    cabecalhos = {"Accept": "application/vnd.github+json", "User-Agent": "readme-updater"}
    if token := os.getenv("GITHUB_TOKEN"):
        cabecalhos["Authorization"] = f"Bearer {token}"
    requisicao = urllib.request.Request(url, headers=cabecalhos)
    with urllib.request.urlopen(requisicao, timeout=30) as resposta:
        return json.load(resposta)


def deve_exibir(repo):
    return (
        not repo["fork"]
        and not repo["archived"]
        and repo["description"]
        and repo["name"] != USUARIO
        and not IGNORAR.match(repo["name"])
    )


def montar_cartoes(repos):
    linhas = []
    for i, repo in enumerate(repos, 1):
        alt = escape(f"{repo['name']}: {' '.join(repo['description'].split())}")
        linhas.append(
            f'<a href="{repo["html_url"]}"><img width="100%" src="assets/cartao-{i}.svg" alt="{alt}"></a>'
        )
    return "\n".join(linhas)


def main():
    repos = sorted(filter(deve_exibir, buscar_repositorios()),
                   key=lambda repo: repo["pushed_at"], reverse=True)
    if not repos:
        raise SystemExit("Nenhum projeto encontrado; README mantido como está.")

    texto = README.read_text(encoding="utf-8")
    if INICIO not in texto or FIM not in texto:
        raise SystemExit("Marcadores de projetos não encontrados no README.")

    antes, resto = texto.split(INICIO, 1)
    depois = resto.split(FIM, 1)[1]
    novo = f"{antes}{INICIO}\n{montar_cartoes(repos[:QUANTIDADE])}\n{FIM}{depois}"
    README.write_text(novo, encoding="utf-8", newline="\n")
    ASSETS.mkdir(exist_ok=True)
    imagens = {"painel.svg": gerar_painel(repos), **gerar_pecas(repos[:QUANTIDADE])}
    for nome, conteudo in imagens.items():
        (ASSETS / nome).write_text(conteudo, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
