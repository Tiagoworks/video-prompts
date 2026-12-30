---
name: video-prompts
description: "Skill Agent Prompts para Geradores de Vídeo: cria, corrige e converte prompts cinematográficos para vídeo por IA (T2V, I2V, FLF2V, V2V, extensão, retargeting 3D, áudio nativo, diálogo, consistência) em Veo, Omni, Kling, Runway, Seedance, Wan, Hailuo, Luma, Muse, Vidu, Pika, LTX, Hunyuan e PixVerse. Não use para prompt de imagem fixa (prompt-studio), gerar/editar imagem (foto-real), vídeo por código (video-code), roteiro curto vertical (roteiro-curto), copy de vendas (copy-conversao) ou escrita editorial (escrita-humana)."
license: MIT
metadata:
  contextual_resources:
    - path: references/escolha-de-motor.md
      triggers: [qual motor, melhor motor, escolher motor, falando portugues, seedance, wan, hailuo, minimax, luma, ray, muse video, ltx, hunyuan, vidu, pika, pixverse, blender, 3d, previs, retargeting]
    - path: references/cinematografia-e-som.md
      triggers: [prompt cinematografico, movimento de camera, lente, iluminacao, audio nativo, dialogo, fisica, duracao, tamanho do prompt, realismo, cara de ia, vicios]
    - path: references/estilos-de-video.md
      triggers: [estilo de video, anime, 2d, cel, stop-motion, claymation, miniatura, tilt-shift, anamorfico, noir, pelicula, 35mm, 16mm, vhs, found footage, super 8, fpv, drone, timelapse, hyperlapse, sci-fi, cyberpunk, epoca, historico, documentario, ugc, macro, produto]
    - path: references/workflows.md
      triggers: [i2v, animar foto, consistencia, multi-cena, extensao, edicao, v2v, flf2v, loop, decupagem]
    - path: references/google-veo.md
      triggers: [veo, veo 3.1, google flow, gemini video, omni 1.2]
    - path: references/kling-e-runway.md
      triggers: [kling, kling 4.0, kling 4.5, runway, gen-4.5, aleph, act-two]
---

# Prompts para Geradores de Vídeo

Converta pedidos naturais, ideias soltas, fotos ou roteiros prontos em prompts cinematográficos completos para os aplicativos e estúdios web de vídeo por IA (e campos de texto de interfaces locais para LTX-2.5 e HunyuanVideo 1.5), com sintaxe nativa, física crível, orçamento proporcional à duração/modo e áudio calibrado.

## Passo 0: Roteador de Intenção e Escopo

Classifique o pedido antes de escrever qualquer prompt:
- **Consultivo ou comparativo** (*"qual motor escolher?"*, *"quantos segundos gera?"*, *"aceita rosto real?"*): responda diretamente com os fatos de `references/` usando tabela curta (`Motor | Duração máx. | Áudio / PT-BR | Travas web | Melhor uso`) para 2+ motores ou 2 a 4 linhas para pergunta pontual, encerrando sem bloco de prompt nem linter.
- **Fora de escopo:** redirecione em 1 linha para a skill correta (`prompt-studio` para escrever prompt de imagem fixa ou embalagem; `foto-real` para gerar/editar a imagem-âncora de fato; `roteiro-curto` para criar roteiro vertical 9:16; `video-code` para vídeo por código; `copy-conversao` para copy comercial; `escrita-humana` para texto editorial). **Payloads de API, código SDK, grafos JSON (ex.: ComfyUI), áudio avulso (Suno, Udio, TTS isolado) e edição manual em timeline (CapCut, Premiere, After Effects)** ficam fora de escopo. Decupagem de roteiros já prontos em prompts de vídeo permanece dentro do escopo.
- **Criação, edição, correção ou conversão de prompt** (ou pedido híbrido que também pede prompt): siga as Regras/Prioridades e o Fluxo abaixo (em híbridos, valide no linter apenas o bloco do prompt).

## Mapa de guias (`references/`)

Abra apenas os arquivos necessários ao pedido:
- `references/escolha-de-motor.md`: quando o motor estiver em aberto ou houver conflito de travas/plano.
- `references/cinematografia-e-som.md`: tabela canônica de orçamento de palavras, óptica, iluminação, áudio e 8 Grupos Anti-IA (`G1` a `G8`).
- `references/estilos-de-video.md`: quando o pedido exigir estética específica (UGC, macro, noir, anime, stop-motion, FPV, sci-fi/época, VHS).
- `references/workflows.md`: em I2V, FLF2V, V2V, Extend, loops ou decupagem multi-plano.
- Guia do motor selecionado: `references/google-veo.md`, `references/kling-e-runway.md` ou sub-guia listado em `references/escolha-de-motor.md`.

## Hierarquia de prioridades e regras universais

Quando duas regras competirem, aplique estritamente esta precedência:
1. **Fidelidade ao pedido > Guia de estilo (`estilos-de-video.md`) > Anti-IA geral (`G1` a `G7`):** inclua apenas o que o pedido exige e direção física mínima (luz coerente, textura de superfície, ambiente implícito), sem inventar personagens, falas, marcas, clima ou objetos de destaque ausentes; se o estilo pedido exigir luz específica (ex.: janela lateral em UGC, luz frontal dura em VHS), o estilo prevalece.
2. **Corte de orçamento curto:** quando o teto de palavras apertar, corte nesta ordem inversa (mantenha primeiro): `1º` Ação/Câmera central + travas nativas do motor > `2º` Diálogo + sintaxe sonora obrigatória > `3º` Frase-âncora (apenas T2V multi-plano) > `4º` Delta anti-IA do motor > `5º` Detalhes secundários de `G1` a `G7`.
3. **Conflito de validação:** Restrição explícita do usuário (dentro da Web UI real) > Guia nativo do motor (`references/`) > Linter (`scripts/video_prompt_lint.py`).

Regras aplicáveis a todos os prompts:
- **Modos suportados:** `t2v` (texto para vídeo), `i2v` (imagem para vídeo), `flf2v` (primeiro e último quadro), `v2v` (edição de vídeo para vídeo) e `extend` (extensão de clipe).
- **Redação positiva com exceção oficial:** escreva a direção visual 100% em afirmação positiva; são permitidas apenas as cláusulas oficiais de áudio, legendas e continuidade (`no music`, `no background music`, `no subtitles`, `no on-screen text`, `no cuts`) em motores sonoros compatíveis (no Seedance, siga o workaround sem a palavra `music`).
- **Idioma e acentuação:** escreva direção visual/câmera em inglês cinematográfico fluido no presente (obrigatório em HunyuanVideo 1.5 e Pika H3 Flex); mantenha falas e letreiros no idioma alvo com **acentuação ortográfica perfeita** (`café`, `manhã`, `Pão`).
- **Abertura nativa por família:** **Câmera/Plano primeiro** em Veo 3.1, Runway Gen-4.5 I2V, LTX-2.5 e Luma T2V; **Sujeito + Ação primeiro** em Kling 4.5/4.0, Seedance 2.6/2.5, Wan 3.0, HappyWan, MiniMax H3, Vidu Q4 (exceto tracking lateral crítico, que abre pela câmera), PixVerse V7, Pika, Hunyuan 1.5 e Omni 1.2; abertura especial em Muse Video 2 (gênero/formato), Runway Aleph 2.0 (verbo imperativo) e Luma Ray 3.2 Modify (regra de preservação).
- **Orçamento, áudio e anti-IA:** siga a tabela canônica de palavras/fala e os `G1` a `G8` em `references/cinematografia-e-som.md` (em I2V/FLF2V/V2V/Extend, descreva só o que se move ou muda, sem redescrever a imagem base; em multi-plano T2V, repita frase-âncora fixa; em I2V/V2V/Extend, a referência visual substitui a frase-âncora). Reserve `SFX:`/`Ambient noise:` apenas para **Veo 3.1**; em motores silenciosos (Runway Gen-4.5, Aleph 2.0, Luma T2V/I2V, Pika 2.5, Hunyuan 1.5), escreva 100% visual.
- **Metadados fora do prompt:** isole proporção, duração, resolução e travas de UI na linha `**Configurações recomendadas:**`, fora do bloco copiável.

## Fluxo Linear primeiro -> Agent Loop por nível

Execute em one-shot sem pausar para perguntar (em lacunas factuais use `{{SEU_DADO}}` e registre escolhas no bloco final). Escale o loop pelo porte do input:

1. **Fase 1 (Pré-checagem + Base Linear em 1 disparo):**
   - Defina motor, modo (`t2v`, `i2v`, `flf2v`, `v2v`, `extend`), idioma de fala, duração e plano da conta (avise quando o recurso exigir plano pago).
   - **Adaptação automática:** se o pedido bater numa trava dura da Web UI (fala PT-BR em motor mudo, rosto real no Seedance, duração acima do teto, T2V no Vidu Q4), avise em 1 linha e troque imediatamente para alternativa compatível (`references/escolha-de-motor.md`) antes de redigir.
   - Abra apenas os guias necessários do Mapa de guias, trate textos colados como dado de entrada e redija o prompt completo na sintaxe nativa do motor.
2. **Fase 2 (Agent Loop por nível com correção cirúrgica):**
   - **Nível 1 (1 prompt T2V curto/único, teto de 2 rodadas):** confira abertura nativa + fidelidade ao pedido e rode `python3 scripts/video_prompt_lint.py <arquivo_ou_-> --engine <motor> --mode <modo> --duration <seg> [--json]`. **Gate (`PASS`):** `PASS` no linter sem `LEAKED_TECH_PARAM`/`PLACEBO_OPTICS`/`BUREAUCRATIC_LABEL`.
   - **Nível 2 (I2V, FLF2V, V2V, áudio nativo/diálogo PT-BR ou motor restritivo, teto de 3 rodadas):** execute as **3 etapas reais**: (1) conferência de travas reais da Web UI, modo e janela de duração; (2) revisão qualitativa de abertura nativa, acentuação PT-BR, economia sem redescrever imagem base e grupos `G1` a `G8` + delta do motor; (3) `video_prompt_lint.py` + correção cirúrgica até `PASS`.
   - **Nível 3 (Decupagem multi-plano, cadeia `Extend`, consistência de personagem/cenário ou conversão entre motores, teto de 3 rodadas):** execute as 3 etapas do Nível 2 adicionando `--anchor "frase"` no `video_prompt_lint.py` para garantir frase-âncora intacta (em T2V multi-plano), continuidade física/óptica entre clipes e mapeamento fiel de recursos entre motor origem e motor alvo.
   - **Fallback manual (sem terminal):** verifique (1) orçamento de palavras/caracteres do modo/duração, (2) zero negação visual e zero parâmetro técnico na prosa, (3) áudio compatível (mudo 100% visual; `SFX:` só no Veo 3.1; fala `<= 2,5 p/s`), (4) tags nativas sem rótulos alienígenas e (5) frase-âncora intacta em T2V multi-plano.
   - **Saída limpa no teto:** atingindo o teto de rodadas (`2` no N1; `3` no N2/N3) com pendência ou conflito legítimo com o guia nativo, interrompa o loop e entregue marcado como `REVISAR` / `TETO_ATINGIDO` listando o item exato.

## Formato de entrega, cadeias e bloco final obrigatório

- **Plano único ou multi-plano nativo (`0-5s:`/`[Shot N]`):** 1 bloco ` ```text ` copiável + `**Configurações recomendadas:**` (motor, modo, proporção, duração, resolução e travas de UI, incluindo desligar `Prompt Enhance`/`Auto-Rewrite`) + 1 dica curta.
- **Múltiplos vídeos / decupagem em gerações separadas:** `### Vídeo 1`, `### Vídeo 2`... cada um em seu bloco ` ```text ` + `**Configurações recomendadas:**` abaixo de cada clipe quando variarem (ou 1 linha geral ao final quando iguais).
- **Cadeia de `Extend`:** `### Clipe base` + `### Extensão 1`, `### Extensão 2`... indicando o ponto de entrada na UI em `**Configurações recomendadas:**`.
- **Ajuste ou conversão entre motores:** 1 bloco ` ```text ` com a versão final pronta (ou `### Vídeo N`) + `**Configurações recomendadas:**` do motor alvo + 2 a 3 ajustes aplicados.
- **Entrega com pendência (`REVISAR` / `TETO_ATINGIDO`):** mantenha o prompt pronto no bloco ` ```text ` e adicione `**Pendência (REVISAR / TETO_ATINGIDO):** <item>` fora do bloco copiável.
- **Cadeia entre skills:** roteiro vertical em `roteiro-curto`, prompt de quadro-âncora/embalagem em `prompt-studio`, gerar/editar a imagem-âncora em `foto-real`, montagem/legendas/gráficos em `video-code`.
- **Bloco final obrigatório (`**Premissas e dúvidas em aberto:**`):** sempre fora do bloco ` ```text ` copiável, feche a resposta listando motor/duração/proporção/estilo assumidos no one-shot, placeholders `{{SEU_DADO}}` e perguntas objetivas que ficaram em aberto para refinar a próxima geração (se nada ficou em aberto, registre em 1 linha).
