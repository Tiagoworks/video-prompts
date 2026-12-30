# ByteDance Seedance (2.6 e 2.5)

Planos de `4 a 30 s` com áudio nativo e referências multimodais (`@Image1`, `@Video1`, `@Audio1`) na Web UI (Dreamina / Jimeng).

## Referências, rostos reais e travas web

- **Orçamento de referências:** `Seedance 2.6/2.5 Std` aceita até `30` imagens, `10` vídeos (`<= 30 s` totais) e `10` áudios (`<= 30 s`, teto de `50` arquivos); `Flash` aceita `10/5/5` (`20` arquivos). Declare a função de cada tag nos primeiros tokens (`@Image1 defines outfit only; @Video1 drives camera orbit only`).
- **Rostos humanos reais bloqueados:** o upload livre de fotos/vídeos de rostos humanos reais é **bloqueado** (`Real human faces are not supported`), aceitando apenas presets, retratos gerados por IA ou biblioteca autorizada. Para rostos reais livres em PT-BR, redirecione para **Kling 4.0** ou **MiniMax H3**.
- **Travas de modo e resolução:** `Edit`, `Extend` e `First+Last Frame` travam a proporção em **`adaptive`** (mesma proporção do arquivo original); `Draft 480p` existe apenas no **2.5 Std** (não no 2.6 Std); `4K` não existe no Flash.

## Estrutura temporal, redação e som

- **Abertura:** **Sujeito + Ação principal** na 1ª frase, câmera e luz na 2ª frase e som no fechamento. Em I2V, abra com `Use @Image1 as the first frame.` e descreva apenas o movimento.
- **Blocos contíguos e single-take:** use intervalos contínuos (`0-5s:`, `5-12s:`, `12-20s:`) separados por linha em branco com 1 ação a cada `3 a 5 s` e `>= 2 s` finais de assentamento. Para tomada contínua, abra com `One continuous unbroken single-take shot.`.
- **Wrappers e regra anti-Elefante-Rosa (sem a palavra `music`):** no Seedance, escrever `no music` pode acionar geração de trilha sonora (**Efeito Elefante Rosa**). Use `{fala}` para diálogo curto (`<= 16` palavras com acentuação PT-BR completa), `<SFX>` para efeito sonoro pontual, **omita `()` e `【】`** (que podem vazar ruído/artefato) e abra/feche o som com `room tone` seco **sem escrever a palavra `music`**:
  - Formato de fala: `Personagem in Brazilian Portuguese: {fala com acentos}.`
  - Fechamento de som: `Sound: <steady sneaker steps on wet concrete>, cool morning breeze, dry quiet room tone, no subtitles.`
- **Edit e Extend:** em `Edit`, abra com verbo direto (`Replace`, `Remove`, `Add`) + `leave the rest unchanged`; em `Extend`, parta do último quadro mantendo a mesma proporção (ex.: `Continue from the final frame as the runner slows to a walk along the bridge railing while mist clears, keeping the same overcast dawn light.`).

## Delta exclusivo anti-IA (Seedance)

- **Áudio seco:** nunca escreva a palavra `music` nem use `()` (aplique `{fala}`, `<SFX>` e `dry quiet room tone`).
- **Sombras e 3D:** em cenas escuras, ilumine `1 a 2` pontos mais claro com fonte prática única para evitar **VAE cinza** (codificador lavando pretos profundos em cinza); ao usar guias 3D, suba apenas **clay cinza** (modelo 3D cinza fosco sem textura nem cores, evitando vazamento de render CG para a luz real).

## Micro-template sintático

> Use @Image1 as the subject reference. A runner in a navy jacket strides up wet concrete stairs at dawn while mist drifts between buildings. Smooth medium tracking shot on a 35mm lens following from slightly behind. Sound: <steady sneaker steps on wet concrete>, cool morning breeze, dry quiet room tone, no subtitles.

## Configurações recomendadas

- **Seedance 2.6 / 2.5:** `4-30 s`, `720p`/`1080p` (`4K` onde liberado no 2.6 Std; `Draft 480p` só no 2.5 Std); `Edit`/`Extend`/`FLF2V` mantêm proporção `adaptive`.
