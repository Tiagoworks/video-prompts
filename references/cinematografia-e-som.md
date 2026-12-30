# Cinematografia, Física e Design de Som

Fonte canônica de orçamento de palavras, vocabulário cinematográfico positivo, iluminação variada, física crível, áudio limpo e os **8 Grupos Globais Anti-Cara-de-IA**.

## 1. Orçamento canônico por duração e modo

Defina o tamanho do prompt antes de detalhar câmera, luz e física (valores sincronizados com `scripts/video_prompt_lint.py`):

- **I2V, FLF2V, V2V e Extend:** `20 a 75` palavras até `10 s` (`6 a 75` em Aleph/Pika); `25 a 140` palavras em `11 a 20 s`; `40 a 220` palavras acima de `20 s`. Descreva apenas movimento, câmera, edição ou próxima batida sem redescrever o que já está na imagem base.
- **T2V (tabela base):**

| Duração (T2V) | Tamanho do prompt | Estrutura recomendada | Fala máx. (`2,0 a 2,5 p/s`) |
| :--- | :--- | :--- | :--- |
| **2 a 5 s** | `30 a 90` palavras | 1 ação em curso + assentamento, 1 câmera simples | `5 a 12` palavras |
| **6 a 10 s** | `50 a 140` palavras | 1 arco completo de ação + câmera + áudio nativo | `15 a 25` palavras (`15 a 20` em `8 s`) |
| **11 a 16 s** | `80 a 220` palavras | 2 a 4 batidas ou cortes na sintaxe do motor | `22 a 40` palavras |
| **17 a 30 s** | `120 a 340` palavras | 4 a 7 batidas/planos contíguos cobrindo todo o relógio | `35 a 75` palavras |
| **31 a 45 s** | `170 a 460` palavras | 6 a 10 planos/batidas com âncora visual constante | `60 a 110` palavras |
| **46 a 60 s** | `220 a 580` palavras | 8 a 14 planos/batidas com timestamps e áudio por batida | `90 a 150` palavras |

*Exceções estruturais de T2V:* Veo 3.1 (`35 a 90` em `4 s`, `45 a 130` em `6 a 8 s`), Runway Gen-4.5 (`25 a 80` até `5 s`, `30 a 120` até `10 s`, máx. `1.000` chars), Pika 2.5 (`6 a 75` em `5 s`, `15 a 100` em `10 s`), LTX-2.5 (`40 a 130` até `5 s`, `45 a 200` até `10 s`).

## 2. Câmera, suporte, lente e foco

- **Escalas ancoradas:** `ECU` (gota, olho), `CU` / `MCU` (ombros e rosto, diálogo), `MS` (cintura para cima, mãos), `MWS` / `WS` (joelhos/corpo inteiro + espaço), `OTS` (over-the-shoulder, câmera por cima do ombro em diálogo), `POV` (primeira pessoa).
- **Suporte e paralaxe:** em `dolly`, `tracking` ou `orbit`, descreva o deslocamento físico real com início e ponto de parada. Em rostos e produtos, limite órbitas a `30-90 degrees` suaves. Em `zoom`, trave o tripé (`locked tripod while the lens zooms in`). Para letreiros ou rótulos, use `Static locked-off single-shot with fixed frame throughout`.
- **Óptica observável (1 lente por plano):** grande-angular (`wide-angle lens`), neutra (`35mm`/`50mm standard lens`), teleobjetiva (`85mm telephoto lens, compressed background`), macro (`100mm macro lens`) ou anamórfica (`widescreen framing, oval bokeh`). Em `rack focus`, nomeie origem e destino. Expresse velocidade pelo efeito físico (`suspended droplets`, `slight motion blur on fast gestures`) e textura fílmica por grão observável (`fine organic grain`).

## 3. Iluminação motivada, sombras e reflexos

- **Variedade ligada ao ambiente real:** escolha a fonte física que pertence à cena em vez de repetir janela lateral por padrão: luz de topo nublada em exteriores, sol alto duro ao meio-dia, abajur quente `3000K` contra crepúsculo `6500K`, luminária fluorescente prática em escritório/padaria, fogo ou tela de monitor em interiores noturnos, contraluz limpa ao entardecer.
- **Contato e reflexos:** ancore sombras de contato coerentes com a direção da luz em pés e objetos apoiados; vincule reflexos em vidro, água, metal ou espelho diretamente às fontes e gestos reais.

## 4. Física de materiais, mãos e micro-sinais emocionais

- **Cadeia causal, massa e contagem:** declare direção, peso, contato e assentamento final (`First... then... finally...`; `stream stops cleanly`; `exactly two mugs remain`).
- **Mãos e emoções filmáveis:** enquadre mãos em `MS`/3/4 com tarefa concreta (`right hand gripping the mug handle`); traduza emoções em sinais físicos observáveis (cansaço -> pálpebras pesadas, ombros cedendo; tensão -> maxilar travado, olhar desviando; satisfação -> cantos dos olhos enrugando, postura relaxando).

## 5. Áudio nativo e voz

- **Voz e acentuação:** 1 falante por tomada ou campo/contracampo com boca visível, identificado por posição e roupa; preserve **todos os acentos do PT-BR** na fala literal (`café`, `manhã`, `Pão`).
- **Foley e ambiente na sintaxe do motor:** use `SFX:` e `Ambient noise:` apenas no **Veo 3.1**; nos demais motores sonoros, descreva o som em prosa fluida ou na sintaxe nativa listada em `references/escolha-de-motor.md`. Em motores mudos, escreva somente imagem e movimento.

## 6. Grupos globais anti-cara-de-IA (8 famílias universais)

Em **T2V realista**, aplique `G1` a `G8` sem violar a fidelidade ao pedido; em **I2V, FLF2V, V2V e Extend**, aplique apenas os grupos ligados ao que muda (`G2`, `G3`, `G5`, `G6`, `G8`):

- **G1. Pele e rosto real (anti-plástico/same-face):** substitua rostos genéricos por traços assimétricos e textura real (`natural matte skin, visible pores, slight forehead sheen, fine creases`, evitando o gatilho paradoxal `unretouched`); em planos com 2+ pessoas, contraste idade, silhueta e roupa; enquadre rostos em `MCU`/`MS` com giro até `45 degrees`.
- **G2. Atuação humana e micro-movimento (anti-boneco/comercial):** inclua 1 ou 2 micro-ações ociosas (`natural blink, subtle chest rise, slight weight shift`), ocupe as mãos com 1 objeto real quando coerente com o pedido, limite a 1 ação principal por batida e mantenha o sujeito ativo até o corte final.
- **G3. Física com consequência (anti-peso-zero/câmera lenta):** escreva a reação física junto da ação (`heel strikes uneven asphalt, fabric creases at elbow, heavy box settles firmly`), ancore velocidade real (`brisk real-time speed`) e feche a permanência dos objetos.
- **G4. Luz prática e cor honesta (anti-comercial/placebo):** corte adjetivos vazios (`cinematic`, `hyperrealistic`, `8K`) e jargão placebo (`Kodak Vision3`, `180-degree shutter`, `gate weave`, `nits`); use 1 fonte física direcional com limites reais de alcance dinâmico (leve estouro nas altas luzes, ruído fino de luminância nas sombras) e cores contidas fiéis à luz do ambiente.
- **G5. Câmera humana e suporte firme (anti-gimbal robótico):** defina 1 movimento único com início e parada (ou `locked-off tripod`), evite órbitas gratuitas e limite o cenário a 1 plano de fundo com até 2 marcos fixos para evitar textura "respirando".
- **G6. Som ancorado e sem trilha fantasma:** prenda cada som a um impacto visível, declare o ruído mundano do ambiente (`quiet room tone`, `distant street traffic`) e barre música indesejada na sintaxe do motor.
- **G7. Cenário vivo e texto limpo:** ancore 2 marcos espaciais fixos, arquitetura local real (ex.: rua brasileira vs. subúrbio americano), `2 a 3` props principais com sinais de uso e zero placas miúdas ao fundo (para embalagens/rótulos exatos, gere imagem antes em `foto-real` e anime em I2V).
- **G8. Ritmo, modo e integridade da entrada:** não invente elementos fora do pedido, corte referências na proporção exata da saída e desligue reescritores automáticos da interface.
