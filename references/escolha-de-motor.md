# Escolha Rápida de Motor

Selecione 1 motor primário aplicando esta **ordem de desempate** quando requisitos competirem:
`1º` Bloqueio duro de plataforma (rosto real, ausência de T2V, idioma obrigatório) > `2º` Modo solicitado (`V2V`, `FLF2V`, `I2V`, `Extend`, `T2V`) > `3º` Fala nativa/lip-sync no idioma alvo > `4º` Duração máxima em passe único > `5º` Resolução/HDR > `6º` Estilo/efeitos.

**Travas duras e tetos de plano gratuito (checar antes de abrir o sub-guia):**
- **Seedance 2.6/2.5:** bloqueia upload livre de rostos humanos reais.
- **Vidu Q4 Preview:** sem T2V (apenas I2V/Ref2V); plano grátis trava em `540p` e `10` refs/mês.
- **Veo 3.1:** teto de `8 s` (Flow Lite em `720p` sem Extend); **Omni 1.2:** plano grátis fica em `3 a 10 s` (pago libera `11 a 15 s` + `Extend`).
- **HunyuanVideo 1.5:** apenas inglês/chinês e silencioso; **Pika 2.5:** silencioso, plano grátis trava em `480p`.

## Matriz por objetivo e capacidade de áudio

| Objetivo principal | Motor primário | Alternativa | Áudio / PT-BR, uso e guias |
| :--- | :--- | :--- | :--- |
| **Fala nativa em PT-BR** | Kling 4.5 Preview / 4.0 ou MiniMax H3 | HappyWan Prime ou Veo 3.1 | PT oficial (Kling 4.5/4.0, H3, HappyWan); `in Brazilian Portuguese` no Veo 3.1 (`kling-e-runway.md`, `sub/minimax-hailuo-e-luma.md`, `sub/wan.md`, `google-veo.md`) |
| **Comercial, produto ou Reels rápido** | Kling 4.0 ou Google Veo 3.1 | Seedance 2.6 | Áudio nativo; barre trilha na sintaxe de cada motor (`no music`/`no background music`, ou room tone seco sem `music` no Seedance) (`google-veo.md`, `kling-e-runway.md`, `sub/seedance.md`) |
| **Multi-plano nativo (15 a 45 s)** | Kling 4.5 Preview / 4.0 ou Seedance 2.6 | HappyWan Prime (45 s) ou Wan 3.0 (30 s) | Áudio nativo; blocos contíguos (`0-3s:` Kling/Seedance; `@Image 1` HappyWan; `Image 1` Wan 3.0) (`kling-e-runway.md`, `sub/seedance.md`, `sub/wan.md`) |
| **I2V limpo e controlado** | Runway Gen-4.5 ou Kling 4.0 | Veo 3.1 ou Luma Ray 3.2 | Gen-4.5 e Luma T2V/I2V operam em vídeo silencioso (100% visual) (`kling-e-runway.md`, `google-veo.md`, `sub/minimax-hailuo-e-luma.md`) |
| **Edição cirúrgica de vídeo (V2V)** | Runway Aleph 2.0 (imperativo: remover/trocar objeto) | Luma Ray 3.2 Modify V2 (declarativo: luz/clima preservando áudio) ou Seedance Edit | Aleph é silencioso; Luma Modify preserva áudio original; Seedance suporta áudio (`kling-e-runway.md`, `sub/minimax-hailuo-e-luma.md`, `sub/seedance.md`) |
| **VFX, HDR e color grading** | Luma Ray 3.2 (HDR / OpenEXR) | Runway Gen-4.5 ou Kling 4.0 | Luma e Runway são silenciosos em T2V/I2V; Kling 4.0 traz áudio nativo (`sub/minimax-hailuo-e-luma.md`, `kling-e-runway.md`) |
| **Consistência de rosto e personagem** | Vidu Q4 (`@1`/`@2`) ou Kling 4.0 | Wan 3.0 / HappyWan ou Runway Act-Two | Vidu Q4 tem áudio nativo (EN); Act-Two transfere áudio do vídeo-guia (`sub/open-source-e-alternativos.md`, `kling-e-runway.md`, `sub/wan.md`) |
| **Retargeting 3D (transferir movimento) / previs (pré-visualização 3D)** | Meta Muse Video 2 (`@Video1`) | Seedance 2.6 ou Kling 4.0 | Muse 2 tem áudio nativo (prioriza EN) (`sub/meta-muse-video.md`, `sub/seedance.md`, `kling-e-runway.md`) |
| **Fluxo local / pesos abertos (texto de prompt)** | Lightricks LTX-2.5 (áudio nativo) | HunyuanVideo 1.5 (silencioso, texto 3D) | LTX-2.5 em parágrafo único; Hunyuan focado em imagem (`sub/open-source-e-alternativos.md`) |
| **Efeitos rápidos ou ação estilizada** | PixVerse V7 (até 60 s, áudio) | Pika 2.5 (silencioso) / H3 Flex (áudio) | Escolha V7/H3 Flex para som ou Pika 2.5 para visual puro (`sub/open-source-e-alternativos.md`) |

## Índice de sub-guias (`references/sub/`)

- **ByteDance Seedance 2.6 e 2.5:** `references/sub/seedance.md`
- **Alibaba Wan 3.0 e HappyWan Prime:** `references/sub/wan.md`
- **MiniMax H3 e Luma Ray 3.2 / 3.14:** `references/sub/minimax-hailuo-e-luma.md`
- **Meta Muse Video 2:** `references/sub/meta-muse-video.md`
- **LTX-2.5, HunyuanVideo 1.5, Vidu Q4, Pika e PixVerse:** `references/sub/open-source-e-alternativos.md`
