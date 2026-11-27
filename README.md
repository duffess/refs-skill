# refs-skill

**Uma biblioteca de referências de design que a sua IA sabe usar.**

Uma skill para o [Claude Code](https://claude.com/claude-code) com 65 sites de referência (galerias de sites, motion, landing pages, interface, tipografia, identidade visual, moodboard, prêmios e 3D), cada um com uma linha dizendo para que serve. A skill não entrega só uma lista de links: pede para ela "hero com vídeo", e ela abre os sites certos, acha exemplos de verdade e devolve o que vale aproveitar de cada um.

```
/refs-skill buscar site 3d
```

| Exemplo | Onde achei | O que pegar |
|---|---|---|
| RÜPAL – Rückerl Paletten | Awwwards | A rolagem conta a história do produto: um palete em 3D se monta e vai para o caminhão numa rolagem só |
| Googly Eyes | Spline | Personagens com olhos que seguem o mouse, feitos sem programar |
| … | … | … |

---

## Sumário

- [Para quem é](#para-quem-é)
- [O que tem dentro](#o-que-tem-dentro)
- [Instalação](#instalação)
- [Como usar](#como-usar)
- [Todos os comandos](#todos-os-comandos)
- [Como a busca funciona](#como-a-busca-funciona)
- [Personalizar a lista](#personalizar-a-lista)
- [Testar os links](#testar-os-links)
- [Manter uma cópia no Obsidian (opcional)](#manter-uma-cópia-no-obsidian-opcional)
- [Perguntas frequentes](#perguntas-frequentes)
- [Contribuir](#contribuir)
- [Licença](#licença)

---

## Para quem é

- Para quem **desenha sites, marcas, posts ou motion** e quer repertório antes de começar.
- Para quem **programa com IA** e quer que ela olhe referências de verdade antes de inventar um layout.
- Para quem tem uma pasta de favoritos bagunçada e quer um lugar só, com a IA mantendo a lista em dia.

Você não precisa saber programar para usar. Basta conversar com o Claude Code.

## O que tem dentro

| Arquivo | O que é |
|---|---|
| `SKILL.md` | As instruções da skill: os modos, o formato das respostas e as regras. É o arquivo que o Claude lê. |
| `sites.md` | A lista de sites, por categoria, com uma linha de "para que serve" em cada. É o arquivo que você edita. |
| `checar.py` | Um script que testa se os links da lista continuam no ar. Usa só Python, sem instalar nada. |
| `README.md` | Este arquivo. |

As categorias da lista:

| Categoria | Sites | Exemplos |
|---|---|---|
| Galerias de sites | 19 | Awwwards, SiteInspire, Land-book, recent.design, One Page Love, Httpster |
| Prêmios | 3 | CSS Design Awards, The FWA, Webby Awards |
| Motion e interação | 9 | Hoverstat.es, Motion, 60fps, GSAP Showcase, Codrops, Rive |
| Landing page, SaaS e seções | 8 | landing.love, Landingfolio, Navbar Gallery, Footer Design |
| UI, app e celular | 6 | Mobbin, Page Flows, Refero, Dribbble, Behance |
| Moodboard | 4 | Savee, Cosmos, Are.na, Pinterest |
| Tipografia | 8 | Fonts In Use, Typewolf, Fontshare, Google Fonts, Uncut |
| Identidade visual e logo | 6 | The Brand Identity, BP&O, Brand New, Logobook |
| 3D | 2 | Spline, three.js examples |

Os sites marcados com ★ são os favoritos de quem mantém a lista. A skill dá preferência a eles quando servem para o que você pediu.

## Instalação

Você precisa do [Claude Code](https://claude.com/claude-code) instalado. Para o modo `checar`, também precisa do Python 3 (qualquer versão recente).

### Opção 1: para usar em todos os seus projetos (recomendado)

Clone o repositório dentro da pasta de skills pessoais do Claude Code.

**macOS e Linux**

```bash
git clone https://github.com/duffess/refs-skill.git ~/.claude/skills/refs-skill
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/duffess/refs-skill.git "$env:USERPROFILE\.claude\skills\refs-skill"
```

### Opção 2: só para um projeto

Na raiz do projeto, clone dentro de `.claude/skills/`. Assim, quem trabalhar no mesmo projeto recebe a skill junto.

```bash
git clone https://github.com/duffess/refs-skill.git .claude/skills/refs-skill
```

### Opção 3: sem git

Baixe o ZIP pelo botão **Code → Download ZIP** no GitHub, descompacte e coloque a pasta com o nome `refs-skill` em `~/.claude/skills/` (no Windows, `C:\Users\<seu usuário>\.claude\skills\`).

### Conferir se deu certo

Abra o Claude Code e digite `/refs-skill compacto`. Se aparecer a lista de categorias com a contagem de sites, está instalada. Se o comando não aparecer, feche e abra o Claude Code de novo, porque as skills são lidas quando ele inicia.

### Atualizar

```bash
cd ~/.claude/skills/refs-skill
git pull
```

Se você editou a sua `sites.md`, o `git pull` pode avisar que há conflito. Veja [Personalizar a lista](#personalizar-a-lista).

## Como usar

Existem dois jeitos.

**1. Chamando a skill pelo nome.** Digite `/refs-skill` seguido do que você quer:

```
/refs-skill buscar rodapé com o nome gigante
/refs-skill compacto tipografia
/refs-skill add https://um-site-que-eu-gosto.com
```

**2. Deixando o Claude chamar sozinho.** Ele usa a skill quando você pede referência ou inspiração, mesmo sem citar o nome:

> "Me mostra uns exemplos de landing page para clínica antes de começar o layout."

> "Quero um hero com 3D. Tem referência disso?"

## Todos os comandos

| Comando | O que faz | Abre sites? |
|---|---|---|
| `/refs-skill` | Usa o modo **buscar** com o tema do que você está fazendo. Se não der para saber o tema, mostra as categorias e pergunta. | Sim |
| `/refs-skill compacto` | Mostra só as categorias e quantos sites cada uma tem. | Não |
| `/refs-skill compacto <categoria>` | Mostra só os links de uma categoria, um por linha. Ex.: `compacto motion`. | Não |
| `/refs-skill buscar <tema>` | Acha de 5 a 8 exemplos reais do tema e diz o que aproveitar de cada um. Escrever só o tema também funciona: `/refs-skill hero com vídeo`. | Sim |
| `/refs-skill moodboard <tema>` | Faz a busca, tira prints dos exemplos e monta uma página para ver tudo lado a lado (até 12). | Sim |
| `/refs-skill add <url> [categoria]` | Testa se o site está no ar, abre, escreve o "para que serve" e coloca na lista com ★. Avisa se o site já estiver lá. | Sim |
| `/refs-skill tirar <nome>` | Tira um site da lista. Se o nome bater com mais de um, pergunta qual. | Não |
| `/refs-skill checar` | Testa todos os links e mostra os que saíram do ar. Pergunta antes de tirar qualquer um. | Não |
| `/refs-skill briefing <tema>` | Separa de 8 a 12 referências, cada uma com o motivo, prontas para mandar a um designer ou colar num documento. | Às vezes |

## Como a busca funciona

O modo `buscar` é o coração da skill. Em cada busca, o Claude:

1. **Transforma o pedido numa pergunta concreta.** "Algo bonito para o topo" vira "hero com uma imagem ou vídeo no meio da frase".
2. **Escolhe de 3 a 5 sites da lista** que respondem a essa pergunta, e não a lista inteira.
3. **Abre cada site e chega nos exemplos**, usando a busca e os filtros do próprio site. Ele não para na página inicial.
4. **Devolve uma tabela** com o exemplo (e o link direto), onde achou e o que pegar dele, em uma linha.
5. **Diz qual exemplo responde melhor** ao que você pediu, e por quê.

Duas regras valem sempre:

- **Só entra exemplo que ele abriu e viu.** Se um site não carregar, ele avisa e troca por outro.
- **Referência é para entender o princípio, não para copiar.** A resposta fala do que o exemplo faz ("a rolagem monta o produto"), nunca "faz igual a este".

### Para a busca funcionar, o Claude precisa de um navegador

Os modos que abrem sites (`buscar`, `moodboard`, `add`) precisam que o Claude Code consiga abrir páginas. Qualquer um destes serve:

- o **navegador embutido** do app Claude para desktop;
- a extensão **Claude in Chrome**;
- um servidor MCP de navegador, como o do Playwright.

Sem navegador, o Claude ainda consegue ler o texto das páginas, mas não vê os exemplos, e a busca fica bem mais fraca. Os modos `compacto`, `tirar`, `checar` e `briefing` funcionam sem navegador.

## Personalizar a lista

A lista é sua. Há dois jeitos de mudar:

**Pelo Claude (mais fácil):**

```
/refs-skill add https://site-novo.com motion
/refs-skill tirar Pinterest
```

**Editando o `sites.md` direto.** Cada site é uma linha de tabela, dentro da categoria:

```markdown
| ★ [Nome do site](https://endereco.com/) | Para que serve, em uma linha |
```

- O ★ no começo é opcional. Use nos seus favoritos.
- Para criar uma categoria nova, escreva um título `## Nome da categoria` e copie o cabeçalho de uma tabela que já existe.
- Escreva o "para que serve" pensando em quem vai escolher: "Só rodapés", e não "Site muito legal".

**Se você editou a lista e quer continuar recebendo atualizações:** faça um fork do repositório no GitHub e clone o seu fork, em vez do original. Assim a sua lista fica no seu fork, e você traz as novidades daqui quando quiser.

## Testar os links

Sites saem do ar e mudam de endereço. Para conferir a lista inteira:

```
/refs-skill checar
```

Ou rode o script direto, de dentro da pasta da skill:

```bash
python checar.py          # todos os links
python checar.py awwwards # só os que têm "awwwards" no endereço
```

O resultado fica assim:

```
65 links testados: 65 no ar, 0 fora.
Bloqueiam robô (abrem no navegador): SiteInspire, CodePen, SaaSFrame, Behance
```

"Bloqueia robô" não é problema: alguns sites recusam programas que testam links (devolvem 403 ou 429), mas abrem normalmente no navegador. Só os marcados como `FORA` estão realmente com problema.

## Manter uma cópia no Obsidian (opcional)

Se você quer ver a lista também em outro lugar, como uma nota do Obsidian, crie um arquivo `espelho.txt` na pasta da skill com o caminho do arquivo de destino, um por linha:

```
/Users/voce/Obsidian/Design/Referências.md
```

Depois de cada `add` ou `tirar`, o Claude copia a lista para esse arquivo. O que estiver no topo da nota, antes do primeiro título `##`, é mantido. O `espelho.txt` está no `.gitignore`, então os seus caminhos não vão para o GitHub.

## Perguntas frequentes

**Funciona com outras IAs além do Claude Code?**
O formato `SKILL.md` foi feito para o Claude Code. Os modos dependem de a IA ler esse arquivo e seguir as instruções. Em outras ferramentas, você pode colar o conteúdo do `SKILL.md` nas instruções do projeto e manter a `sites.md` ao lado, mas o comando `/refs-skill` não vai existir.

**Gasta muitos tokens?**
Não muito. O Claude só lê a `sites.md` quando o modo precisa, e na busca abre de 3 a 5 sites, não todos. O `compacto` quase não gasta nada.

**Por que a busca às vezes demora?**
Porque ela abre os sites de verdade e procura dentro deles. Muitos sites de referência carregam vídeos e 3D, e isso leva alguns segundos por página.

**Um site da lista não abre mais. E agora?**
Rode `/refs-skill checar`. Se ele aparecer como `FORA`, use `/refs-skill tirar <nome>` ou troque o endereço no `sites.md`.

**Posso usar as referências num trabalho para um cliente?**
Para estudar e se inspirar, sim. A skill é feita para tirar princípios, e não para copiar. Imagens, marcas e sites continuam sendo dos seus autores.

## Contribuir

Conhece um site de referência bom que não está na lista? Abra um pull request:

1. Adicione a linha na categoria certa do `sites.md`, no formato `| [Nome](https://endereco/) | Para que serve |` (sem ★, que é a marca dos favoritos de quem mantém a lista).
2. Rode `python checar.py <parte do endereço>` e confira que ele está no ar.
3. No pull request, diga em uma frase por que o site merece entrar.

Também vale abrir uma issue para avisar de link quebrado ou sugerir um modo novo.

## Licença

[MIT](LICENSE). Você pode usar, copiar, modificar e distribuir a skill, inclusive em trabalho comercial, desde que mantenha o aviso de licença. A licença vale para os arquivos deste repositório. Os sites da lista, e tudo o que eles mostram, continuam sendo dos seus autores.
