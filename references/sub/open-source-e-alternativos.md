# Open-Source e Alternativos (LTX-2.5, HunyuanVideo 1.5, Vidu Q4, Pika e PixVerse)

## Lightricks LTX-2.5 (`5 a 20 s` no Fast; `6/8/10 s` no Pro; áudio nativo)

- Escreva em **1 único parágrafo contínuo no presente** (`4 a 8` frases), abrindo pelo **enquadramento/câmera**, seguindo com cenário, ação física, movimento de câmera e som natural no final (sem tags `@Image1`, `[Shot 1]` ou `0-3s:`). Em I2V, trave explicitamente objetos parados (`Hold the bottle and table exactly as they are`). Para **diálogo/lip-sync PT-BR fiel**, prefira o modo **Audio-to-Video** enviando áudio gravado/TTS.
- **Delta anti-IA:** limite a 1 sujeito principal com fundo suavemente desfocado contra deriva de detalhes.

## Tencent HunyuanVideo 1.5 (`5`, `8` ou `10 s`; silencioso; apenas EN/ZH)

- **Idioma obrigatório:** aceita **apenas inglês ou chinês** (sempre escreva a direção em inglês). Abra com **Sujeito + Ação + Cenário + Plano/Câmera + Luz + Estilo** encadeando causas (`First..., then..., finally...`), 100% visual sem áudio. Texto bilíngue em placas funciona bem dentro de **aspas duplas** com contexto explícito (`a neon sign reading "BAR"`; aspas simples não renderizam texto).
- **Delta anti-IA:** declare velocidade real (`brisk real-time speed`) contra câmera lenta involuntária.

## Vidu Q4 Preview (`3 a 16 s`; I2V e Ref2V apenas; áudio nativo EN)

- **Sem T2V no Preview:** exige pelo menos `1` imagem (`I2V` ou `Ref2V` [Reference-to-Video]; para texto puro, use outro motor da skill ou a alternativa externa Vidu Q3). Referencie ativos por **`@1`, `@2`** na ordem de upload (`@1 walks through...`). Diálogos funcionam melhor em inglês entre aspas identificando `@1`.
- **Travas web:** aceita até `15` imagens, mas anexar vídeo de referência derruba o teto para **`9`** imagens, desativa `540p` e trava a duração em **`4 a 15 s`** (`16 s` bloqueado). Plano grátis trava em `540p` e `10` referências/mês.
- **Delta anti-IA:** padrão é Sujeito+Ação primeiro, **exceto em tracking lateral crítico** (onde pode virar push-in: abra pela chamada de câmera).

## Pika 2.5 (silencioso) vs. Pika H3 Flex (áudio estéreo nativo)

- **Pika 2.5 (`5` ou `10 s`, mudo):** prompts enxutos (`6 a 75` palavras em `5 s`, `15 a 100` em `10 s`), 100% visuais, focados em 1 ação/transformação (I2V aceita até 1 frase curta); tem campo negativo separado na UI. Plano grátis trava em `480p`. Extensões na web via `Extend Video` e `Pikaframes` (interpolação entre múltiplos quadros-chave, até `25 s`).
- **Pika H3 Flex (`5 a 15 s`, áudio estéreo `32 kHz` + `stems` [faixas separadas de voz, efeitos e ambiente para remixar/mutar na pós]):** **não** tem campo negativo separado; escreva a cena em **inglês** mantendo fala e texto em tela no idioma alvo (`"Texto com acentos"`), use `@Image1`/`@Video1`/`@Audio1` (até `9` img / `3` vid / `3` áud; mínimo `1` visual), cortes `[Shot 2] at 00:04` e feche inline com `Sound: ... No music, no score, no subtitles, no other text.` Base nativa `480p/768p` (`1080p/2K/4K` via upscale).
- **Delta anti-IA:** no Pika 2.5, limite a 1 ação simples por `5 s` contra pulo de etapas; no H3 Flex, enquadre rosto grande em `768p` antes de escalar para `2K` e adicione texto exato na pós.

## PixVerse V7 Preview (`3 a 60 s`; áudio nativo)

- Aceita até `30` imagens (`@nome`, rótulo livre definido pelo usuário ao subir a imagem na UI), `5` vídeos (`@video1`, `<= 30 s` totais; excesso é cortado) e `5` áudios (`@audio1`). Em clipes longos (`15 a 60 s`), separe batidas com timestamps `0,1 s` (`[0.0s]`, `[7.0s]`), integrando falas entre aspas e som em cada batida e fechando com `No music, no subtitles, no text overlays.`. **Trava Preview:** `60 s` + `2K` juntos não são garantidos (demos longas rodam em `720p`).
- **Delta anti-IA:** sem `Last Frame` nativo; espace timestamps `[Xs]` a cada `2 a 3 s` para evitar cortes bruscos.

## Configurações recomendadas

- **LTX-2.5:** `5-20 s` Fast / `6-10 s` Pro.
- **HunyuanVideo 1.5:** `5/8/10 s`, `720p` nativo, silencioso, apenas EN/ZH.
- **Vidu Q4 Preview:** `3-16 s` (`4-15 s` com vídeo de ref.), I2V/Ref2V apenas (grátis `540p`).
- **Pika:** `2.5` (`5/10 s`, silencioso, grátis `480p`) vs. `H3 Flex` (`5-15 s`, áudio nativo + stems).
- **PixVerse V7:** `3-60 s` (`720p` em clipes longos).
