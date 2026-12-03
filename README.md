<p align="right"><strong>Português</strong> · <a href="./README.en.md">English</a></p>

<h1 align="center">Profile README Studio</h1>

<p align="center">
  <strong>Uma skill para agentes de IA que desenha e monta um README de perfil do GitHub feito sob medida para <em>você</em>.</strong><br/>
  Cards SVG animados · uma direção de arte só sua · tema claro e escuro · um card diário do seu nicho · painel de atividade ao vivo · nenhum serviço de terceiros.
</p>

<p align="center">
  <a href="#quatro-pessoas-quatro-perfis">Exemplos</a> ·
  <a href="#como-usar">Como usar</a> ·
  <a href="#como-funciona">Como funciona</a> ·
  <a href="#configurar-o-github">Configurar o GitHub</a> ·
  <a href="#perguntas-frequentes">Perguntas</a> ·
  <a href="#como-contribuir">Contribuir</a>
</p>

<p align="center">
  <a href="./LICENSE"><img alt="Licença MIT" src="https://img.shields.io/badge/licen%C3%A7a-MIT-0f766e" /></a>
  <img alt="Python 3.10+, só biblioteca padrão" src="https://img.shields.io/badge/python-3.10%2B%20·%20s%C3%B3%20stdlib-c2410c" />
  <img alt="Funciona com o Claude Code e outros agentes que carregam skills" src="https://img.shields.io/badge/skill-Claude%20Code-7c3aed" />
</p>

---

A maioria dos READMEs de perfil é uma parede de badges e cards de estatística
iguais aos de todo mundo. Esta skill transforma o seu agente num designer de
marca e dev front-end que **conversa com você, lê o seu portfólio ou uma imagem
de referência, escolhe ou inventa uma direção de arte para você e desenha só os
cards que servem ao seu objetivo**, com as suas cores, o seu tom e no seu idioma.
Depois, configura a automação do GitHub que atualiza tudo sozinha toda manhã.

Dois perfis nunca saem iguais. E tudo é seu: arquivos SVG e scripts pequenos em
Python, sem dependências, guardados no seu próprio repositório.

## Quatro pessoas, quatro perfis

Estas pessoas são fictícias e os perfis foram feitos com a skill. Objetivos,
nichos e personalidades diferentes geram um visual, um conjunto de cards e um
card diário diferentes. *(Os números de atividade são dados de exemplo.)*

### Ava · engenheira de produto · direção `soft` · objetivo: ser contratada

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/ava/hero-dark.svg" />
  <img src="./docs/demo/ava/hero.svg" alt="Hero da Ava Moreno: papel com degradê suave e manchas de cor, nome e cargo, e cartões flutuantes com o status dela e o que está fazendo agora" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/ava/daily-dark.svg" />
  <img src="./docs/demo/ava/daily.svg" alt="Card diário da Ava: princípio de design do dia, Lei da Proximidade, com ilustração" width="100%" />
</picture>

### Kai · engenheiro de confiabilidade (SRE) · direção `terminal` · objetivo: vaga sênior

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/kai/hero-dark.svg" />
  <img src="./docs/demo/kai/hero.svg" alt="Hero do Kai Okafor: grade de pontos, letra monoespaçada e um terminal digitando a apresentação dele" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/kai/daily-dark.svg" />
  <img src="./docs/demo/kai/daily.svg" alt="Card diário do Kai: status HTTP do dia, 429 Too Many Requests, com a referência da RFC" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/kai/telemetry-dark.svg" />
  <img src="./docs/demo/kai/telemetry.svg" alt="Painel de atividade do Kai com dados de exemplo: contribuições, estrelas, seguidores, calendário de contribuições e barra de linguagens" width="100%" />
</picture>

### Lena · desenvolvedora de jogos indie · direção `poster` · objetivo: wishlists para o jogo dela

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/lena/hero-dark.svg" />
  <img src="./docs/demo/lena/hero.svg" alt="Hero da Lena Park: nome enorme em maiúsculas, formas chapadas com contorno grosso e uma faixa escura rolando as habilidades" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/lena/daily-dark.svg" />
  <img src="./docs/demo/lena/daily.svg" alt="Card diário da Lena: truque de game feel do dia, Coyote time" width="100%" />
</picture>

### Ravi · jornalista de dados · direção `editorial` · objetivo: parcerias com redações

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/ravi/hero-dark.svg" />
  <img src="./docs/demo/ravi/hero.svg" alt="Hero do Ravi Menon: capa de revista com o nome enorme em serifa, um ponto final colorido e três colunas de informações" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/ravi/pillars-dark.svg" />
  <img src="./docs/demo/ravi/pillars.svg" alt="Card de princípios do Ravi: mostrar a incerteza, legível primeiro, métodos abertos" width="100%" />
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./docs/demo/ravi/footer-dark.svg" />
  <img src="./docs/demo/ravi/footer.svg" alt="Rodapé do Ravi: Tem um conjunto de dados que merece uma história? com links de contato" width="100%" />
</picture>

Para gerar de novo: `python docs/build_demos.py`. Cada persona é um JSON pequeno em [`docs/personas/`](./docs/personas).

## O que você recebe

- 🎨 **Uma direção de arte feita para você.** Quatro direções prontas (`soft`, `editorial`, `terminal`, `poster`) como ponto de partida, e receitas para inventar outras: planta técnica, caderno, pixel, vidro aurora, grid suíço, circuito… Veja as [direções de arte](./skills/profile-readme-studio/references/art-directions.md).
- 🧩 **Só os cards que fazem sentido.** Um card pode bastar, nove podem ser o certo: hero, sobre, stack, princípios, projetos, serviços, linha do tempo, card diário, atividade, rodapé, ou algo desenhado só para você.
- 🌗 **Claro e escuro** em todos os cards, seguindo o tema de quem visita.
- 📅 **Um card que muda todo dia**, do seu nicho: leis de UX, propriedades CSS, status HTTP, riscos da OWASP, conceitos de ML, truques de game feel, tipos de gráfico… A skill sugere três ideias, escreve 30+ itens corretos e pode desenhar uma ilustração para cada um.
- 📈 **Um painel de atividade ao vivo** com dados da API do GitHub: visitas ao perfil (com histórico além dos 14 dias do GitHub), contribuições inclusive privadas, seguidores ou estrelas, o calendário de 52 semanas, sequências e a sua mistura real de linguagens.
- 🧭 **O passo a passo do GitHub**: repositório do perfil, permissões da automação, token pessoal, contribuições privadas e a primeira execução.

## Como usar

### Antes de começar

- Uma conta no GitHub.
- Um agente de IA que carrega skills: [Claude Code](https://docs.claude.com/en/docs/claude-code/overview), Claude.ai ou outro que leia skills de uma pasta.
- Python 3.10 ou mais novo e Git, para gerar e conferir os cards no seu computador. Não precisa instalar nenhum pacote.
- Opcional: a [GitHub CLI](https://cli.github.com) (`gh`), que deixa a coleta de dados e a publicação mais rápidas.

### 1 · Instale a skill

**No Claude Code**, pelo marketplace de plugins:

```text
/plugin marketplace add emillybudri/profile-readme-studio
/plugin install profile-readme-studio@profile-readme-studio
```

**Em qualquer agente que carrega skills de uma pasta:**

```bash
git clone https://github.com/emillybudri/profile-readme-studio
cp -r profile-readme-studio/skills/profile-readme-studio ~/.claude/skills/
```

**No Claude.ai:** compacte a pasta `skills/profile-readme-studio` num `.zip` e envie como skill personalizada.

### 2 · Peça

> Monte o README do meu perfil do GitHub. Meu usuário é `octocat`.

> Refaça meu perfil combinando com o meu portfólio: https://exemplo.dev, tom divertido, em português.

> Olha esse print de um estilo que eu amo. Quero meu README com essa vibe, e um card diário sobre Rust.

> Coloque um card de "propriedade CSS do dia" no meu perfil e me ajude a configurar o token das visitas.

### 3 · Responda uma rodada de perguntas

Toda pergunta vem com opções prontas e uma recomendação pensada para você,
então dá para pular as que quiser:

| Pergunta | Exemplo de opções |
|---|---|
| **Objetivo** | ser contratada · clientes freelance · estrelas no seu projeto · seguidores · mostrar sua jornada |
| **Tom de voz** | caloroso · técnico e preciso · divertido · minimalista (com uma frase de exemplo escrita para você) |
| **Visual** | duas ou três direções de arte que combinam com você, ou uma referência sua |
| **Cores** | tiradas do seu portfólio, uma paleta pronta ou o seu hex |
| **Cards** | o conjunto recomendado para o seu objetivo e os opcionais |
| **Interativos** | card diário (três ideias do seu nicho), painel de atividade, os dois ou nenhum |
| **Movimento e idioma** | calmo, animado ou parado · qualquer idioma |

### 4 · Aprove o briefing, veja a prévia e publique

A skill resume tudo num briefing curto, monta os cards, abre uma prévia em
claro e escuro, corrige o que precisar e só envia para o seu repositório com a
sua permissão.

## Como funciona

```
1  Coleta      lê seu perfil do GitHub, o README atual, suas linguagens e,
               se você mandar, o seu portfólio ou uma imagem de referência
2  Entrevista  uma rodada: objetivo, tom, visual, cores, cards, card diário,
               movimento e idioma (toda pergunta tem uma recomendação para você)
3  Briefing    um resumo curto que você aprova: direção, paleta e plano de cards
4  Montagem    preenche o brand.json, gera uma paleta acessível, escreve os itens
               do card diário, desenha os cards que o kit não gera e um card
               assinatura seu, renderiza e confere uma prévia
5  Publicação  ensina o repositório, as permissões, o token, as contribuições
               privadas e a primeira execução, passo a passo
```

### O kit que vai para o seu repositório de perfil

```
<você>/<você>
├─ README.md                    gerado a partir do brand.json (ou editado à mão)
├─ brand.json                   identidade, textos, estilo, paleta e cards: a fonte da verdade
├─ data/daily.json              os itens do card diário
├─ assets/                      hero.svg, hero-dark.svg, … (gerados)
│  └─ src/                      os seus desenhos à mão (substituem o gerador de mesmo nome)
├─ scripts/
│  ├─ palette.py                um hex entra → paleta clara e escura com contraste AA garantido
│  ├─ build.py                  renderiza todos os cards nos dois temas (+ README, + preview.html)
│  ├─ sections.py · svgkit.py   geradores e peças de desenho (manchas, ondas, ícones, pílulas…)
│  ├─ theme.py                  motor de temas: um desenho entra, versões clara e escura saem
│  ├─ daily.py · telemetry.py   os cards dinâmicos
│  └─ check.py                  conferência: XML, cores, movimento seguro, texto alternativo
├─ .github/workflows/profile.yml   atualiza o card diário e as estatísticas toda manhã
└─ .gitignore                   ignora o preview.html e o cache do Python
```

### Claro e escuro a partir de um só desenho

Os desenhos nunca têm cores fixas, só papéis como `{{c:accent}}` ou
`{{c:ink2}}`. O motor de temas renderiza cada um duas vezes e o README escolhe
pelo tema de quem visita:

```html
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
  <img src="./assets/hero.svg" alt="…" width="100%" />
</picture>
```

### Aprenda a desenhar os seus cards

O [livro de receitas de SVG](./skills/profile-readme-studio/references/svg-cookbook.md)
explica o que o GitHub permite dentro de um SVG, a anatomia e a escala de
tipografia de um card, os papéis de cor, as animações (e o erro que todo mundo
comete) e receitas de cada forma. Aqui estão elas desenhadas:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./skills/profile-readme-studio/examples/rendered/assets/gallery-dark.svg" />
  <img src="./skills/profile-readme-studio/examples/rendered/assets/gallery.svg" alt="Galeria de receitas: mancha orgânica, faixa de ondas, monograma com órbita, pílulas, janela, card de número, 24 ícones e as classes de animação" width="100%" />
</picture>

Um exemplo desenhado à mão: um hero de terminal que digita a apresentação,
para perfis de back-end, infraestrutura e segurança
([código](./skills/profile-readme-studio/examples/hero-terminal.svg)).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./skills/profile-readme-studio/examples/rendered/assets/hero-terminal-dark.svg" />
  <img src="./skills/profile-readme-studio/examples/rendered/assets/hero-terminal.svg" alt="Exemplo de hero de terminal: nome e cargo sobre uma grade, uma janela de terminal digitando whoami, a stack e uma chamada para ação" width="100%" />
</picture>

## Configurar o GitHub

A skill guia cada passo, mas o resumo é este:

1. **Crie o repositório do perfil**: público e com o mesmo nome do seu usuário (`octocat/octocat`).
2. **Libere a automação**: *Settings → Actions → General → Workflow permissions → Read and write permissions*.
3. **Opcional, token pessoal** (5 minutos): permite mostrar visitas ao perfil e contribuições privadas. Ele fica só nos *secrets* do seu repositório.
4. **Opcional, contribuições privadas**: no seu perfil, *Contribution settings → Private contributions*.
5. **Primeira execução**: *Actions → Profile refresh → Run workflow*. Depois disso, roda sozinha toda manhã.

O guia completo, com uma tabela que explica cada mensagem de erro, está em
[github-setup.md](./skills/profile-readme-studio/references/github-setup.md).

## Usar o kit sem agente

```bash
cp -r skills/profile-readme-studio/kit/. ~/code/<você>/     # seu repositório de perfil
cd ~/code/<você>
python scripts/palette.py "#0f766e" --write                 # sua cor
# edite brand.json e data/daily.json
python scripts/build.py --demo --readme --preview           # abra o preview.html
python scripts/check.py
```

Depois, siga o [guia de configuração do GitHub](./skills/profile-readme-studio/references/github-setup.md).

## Princípios

- **Sob medida.** O visual e os cards saem do seu objetivo, da sua personalidade e das suas referências, nunca de um modelo pronto.
- **Sua voz, seus fatos.** A skill nunca inventa empregos, números ou projetos.
- **Uma linguagem visual.** Mesma largura, cantos, tipografia, cores e movimento em todos os cards.
- **Acessível por padrão.** Contraste AA nos dois temas, texto alternativo de verdade, links em texto e respeito a quem prefere menos movimento.
- **Números honestos.** O commit diário da automação nunca conta como contribuição sua.
- **Seu, não alugado.** Python da biblioteca padrão e SVG estático. Copie, mude e guarde para sempre.

## Perguntas frequentes

<details>
<summary><strong>As animações funcionam no GitHub?</strong></summary>

Sim. O GitHub mostra os SVGs dentro de <code>&lt;img&gt;</code>, que roda animações CSS mas não
JavaScript. Todos os cards também param de se mexer para quem pediu menos movimento no sistema.
</details>

<details>
<summary><strong>Meu perfil vai ficar parecido com o de outra pessoa?</strong></summary>

Não. A skill escolhe a direção de arte, os cards, os textos e o card diário a partir de
você, e tem como regra nunca reproduzir a identidade de outra pessoa, nem a dos exemplos daqui.
</details>

<details>
<summary><strong>Por que não usar um serviço de cards de estatística pronto?</strong></summary>

Eles são ótimos, mas ficam iguais em todo perfil, podem sair do ar ou atingir limite de uso,
e não combinam com a sua paleta nos dois temas. Aqui o painel é desenhado pela sua própria
automação, no seu design.
</details>

<details>
<summary><strong>Preciso de token?</strong></summary>

Não. Sem token você tem contribuições públicas, seguidores, estrelas e linguagens.
O token pessoal (5 minutos, com guia) adiciona visitas ao perfil e contribuições privadas.
Ele fica só nos <em>secrets</em> do seu repositório.
</details>

<details>
<summary><strong>Posso usar minhas fontes?</strong></summary>

SVGs dentro de <code>&lt;img&gt;</code> não carregam fontes da web, então os cards usam fontes do
sistema que você escolhe no <code>brand.json</code>. Para um logo ou assinatura, use uma imagem ou
converta as letras em caminhos.
</details>

<details>
<summary><strong>Quais idiomas funcionam?</strong></summary>

Todos. Textos, texto alternativo, nomes de meses e dias e todos os rótulos do painel são configuráveis.
</details>

## Como contribuir

Receitas novas, nichos para o card diário, direções de arte, paletas, exemplos
desenhados à mão e traduções dos rótulos são muito bem-vindos. Leia o
[CONTRIBUTING.md](./CONTRIBUTING.md) para começar.

## Créditos

Criado por [Emilly Budri](https://github.com/emillybudri), a partir do sistema
por trás do perfil dela, e generalizado para que cada dev tenha um perfil que
reflita a própria personalidade. Licença [MIT](./LICENSE).
