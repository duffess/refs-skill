---
name: refs-skill
description: Biblioteca de sites de referência de design (galerias de sites, motion, landing pages, UI, tipografia, identidade visual, moodboard, prêmios, efeitos em código e 3D), com modos para listar, buscar exemplos de um tema, montar moodboard, adicionar e testar sites. Use quando o usuário pedir referências, inspiração, "sites tipo", "me mostra exemplos", ou quando for desenhar um site, uma landing, uma marca, um post ou um motion e precisar de repertório antes de começar.
argument-hint: "[compacto | buscar <tema> | moodboard <tema> | add <url> | tirar <nome> | checar | briefing <tema>]"
---

# Referências de design

A lista de sites fica em `sites.md`, nesta mesma pasta. Leia só quando o modo pedir. Os sites marcados com ★ são os favoritos de quem mantém a lista: prefira esses quando servirem.

## Modos

O que vem depois de `/referencias-web` escolhe o modo. Sem nada escrito, ou quando a skill entra sozinha no meio de um trabalho, use o modo **buscar** com o tema do trabalho. Se não der para saber o tema, mostre as categorias numa linha cada e pergunte o que a peça precisa.

| Comando | O que faz |
|---|---|
| `compacto` | Só as categorias, com quantos sites cada uma tem. Sem abrir nada. |
| `compacto <categoria>` | Só os links da categoria, um por linha, com o "para que serve" em até 6 palavras. Sem abrir nada. |
| `buscar <tema>` ou só `<tema>` | Acha exemplos reais do tema nos sites (ver abaixo). É o modo padrão. |
| `moodboard <tema>` | Igual ao buscar, mas com prints, montados numa página para ver lado a lado. |
| `add <url> [categoria]` | Põe um site novo na lista. |
| `tirar <nome>` | Tira um site da lista. |
| `checar` | Testa todos os links e mostra os que saíram do ar. |
| `briefing <tema>` | Monta um bloco de referências pronto para mandar a um designer. |

### buscar <tema>

1. Traduza o tema numa pergunta concreta: "hero com vídeo entre as palavras", "rodapé com nome gigante", "fonte grossa e arredondada", "carrossel de Instagram para barbearia".
2. Escolha **de 3 a 5 sites** em `sites.md` que respondam a essa pergunta. Prefira os ★ quando servirem.
3. Abra cada um no navegador embutido, use a busca ou os filtros do próprio site e chegue nos **exemplos**, não na página inicial. Leia com `get_page_text`, e tire print só quando o visual for o que importa.
4. Responda sempre neste formato, com 5 a 8 exemplos:

   | Exemplo | Onde achei | O que pegar |
   |---|---|---|
   | [nome do site ou da peça](link direto do exemplo) | Awwwards | O princípio em uma linha: "o título abre espaço para um vídeo no meio da frase" |

   Depois da tabela, uma linha dizendo qual exemplo responde melhor ao tema e por quê.
5. Só entra exemplo que você abriu e viu. Se um site não carregar, diga qual e troque por outro.

### moodboard <tema>

Faça o buscar e tire um print de cada exemplo. Monte uma página com os prints em grade, cada um com o nome, o link e o "o que pegar", e mostre como artifact ou como arquivo HTML na pasta do projeto, onde fizer mais sentido. Não use mais de 12 prints.

### add <url> [categoria]

1. Rode `python checar.py <parte do endereço>` para ver se o site está no ar.
2. Abra o site e escreva o "para que serve" em uma linha, pelo que você viu.
3. Sem categoria dada, escolha a que mais combina e diga qual foi.
4. Ponha a linha na tabela da categoria em `sites.md`, com ★, porque foi a pessoa que escolheu.
5. Se o site já estiver na lista, diga onde está e não duplique.

### tirar <nome>

Tire a linha de `sites.md` e diga o que saiu. Se o nome bater com mais de uma linha, pergunte qual.

### checar

Rode `python checar.py` (nesta pasta). Mostre os que estão fora, em uma lista. **Pergunte antes de tirar** qualquer um, porque um site pode estar só fora por um momento.

### briefing <tema>

Escolha de 8 a 12 sites da lista (ou exemplos achados com o buscar) que ajudem um designer naquele tema. Entregue uma lista com o link e uma linha de motivo para cada um, pronta para colar num documento ou numa mensagem.

## Regras para todos os modos

- **Referência serve para entender o princípio.** Nunca copie um site, uma marca ou um layout reconhecível, nem o visual de outro estúdio.
- Não abra a lista inteira de uma vez: o trabalho é escolher bem 3 a 5 fontes.
- Alguns sites bloqueiam robô (`checar.py` mostra quais). No navegador eles abrem normal.
- **Cópia opcional:** se existir um arquivo `espelho.txt` nesta pasta, cada linha dele é o caminho de um arquivo que deve ficar igual a `sites.md` (uma nota do Obsidian, por exemplo). Depois de `add` ou `tirar`, copie `sites.md` para cada caminho, mantendo as linhas que já estiverem antes do primeiro `## ` do arquivo de destino. Sem `espelho.txt`, não copie nada.
