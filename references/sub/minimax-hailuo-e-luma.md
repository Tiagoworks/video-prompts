# MiniMax H3 (Hailuo 3) e Luma Ray (3.2 / 3.14)

## MiniMax H3 (áudio estéreo nativo e PT-BR oficial)

- **Prosa natural na Web UI (`hailuoai.video`):** abra com **Sujeito + Ação física + Câmera em linguagem natural + Luz + Áudio** (sem rótulos de ficha técnica). Evite encadear múltiplos `"then"` no mesmo plano para não disparar cortes automáticos.
- **Multi-plano e texto em tela:** abra com `[Shot 1]` e marque cortes pontuais com `[Shot 2] At 00:05.000, the camera cuts to...` (`At MM:SS.mmm`). Suporta texto legível em placas, títulos e UI usando aspas duplas com contexto explícito (`a wooden sign reading "CAFÉ DA SERRA"`).
- **Referências, lip-sync e travas web:** o contador `Refs 0/12` (slot de anexos na UI) aceita no máximo **`12` arquivos combinados** (até `9` imagens, `3` vídeos e `3` áudios; subir `9+3+3=15` é rejeitado e áudio sozinho sem imagem/vídeo é bloqueado). Cite referências na prosa por descrição visual exata (ou `@Image1` quando numerado na UI). Em **H3-Max**, a duração trava em **`5 a 15 s`** (`4 s` bloqueado) e saídas `1080p/2K/4K` são rebaixadas para **`768p`**; no **H3 Std**, `1080p` cai para `768p` e `4K` cai para `2K`. No modo **MiniMax H3 Max Lip Sync** (`5 a 14,8 s`), o áudio PT-BR seco enviado guia a boca: use o prompt de texto apenas para atuação, micro-expressão, postura e câmera (sem repetir a fala).
- **Delta exclusivo anti-IA (MiniMax H3):** o H3 **ignora negações visuais** (escreva a cena 100% positiva; apenas o fechamento sonoro `no background music, no subtitles` atua como trava); corte closes fechados em `3 a 5 s` (deriva facial aos `~2,9 s`), evite rostos distantes (`blob faces`), zere silêncio morto inicial (evita balbucio) e substitua paredes lisas por textura concreta (`matte plaster with subtle hairline cracks`) contra banding.

**Micro-template sintático (MiniMax H3 Web UI):**
> [Shot 1] [Subject + physical action + setting + motivated light]. [Natural camera move]. [Speaker] speaks naturally in Brazilian Portuguese: "[fala PT-BR com acentos]". [Natural action sounds and room ambience], no background music, no subtitles.

## Luma Ray (Ray 3.2 e Ray 3.14)

- **Papel real na Web UI (`app.lumalabs.ai`):**
  - **T2V e I2V (`5 a 10 s`, silencioso):** gera vídeo 100% visual com suporte a **HDR / OpenEXR** para pós-produção; abra pela câmera no T2V e mantenha fraseado positivo no presente em curso (`striding`).
  - **Ray 3.2 (`Modify Video` V2V, até `20 s`):** opera com até `64` keyframes, **sem seletor de duração** (mantém sempre o tempo e o **áudio original** do vídeo enviado). Ative `Lock Faces` em cenas com pessoas, `Lock Bodies` para travar postura/gesto corporal e ajuste `Structure` (`8` preserva rosto/sujeito mudando luz ou cenário; `9` trava o quadro todo).
  - **Ray 3.14 (`Modify`, até `18 s`):** use quando precisar **alterar a duração** ou gerar **loop** em Modify (não possui `Character Reference` nem `Reframe` [reenquadramento de proporção de vídeo existente]).
- **Redação positiva e preservação primeiro (V2V):** no **Ray 3.2 Modify V2**, abra sempre com a **regra de preservação** antes da mudança desejada, com `Enhance` desligado.
- **Delta exclusivo anti-IA (Luma):** peça superfícies secas e foscas (`matte dry concrete, satin fabric`) contra brilho especular excessivo.

**Micro-template sintático (Luma Ray 3.2 Modify V2):**
> Keep the subject's face, body motion, framing, and camera movement exactly unchanged. Transform the overcast afternoon light into warm late-evening streetlamp lighting with realistic wet asphalt reflections.

## Configurações recomendadas

- **MiniMax H3:** `5-15 s`, `Refs 0/12`, desligar `Prompt Enhance`; `H3 Std` até `2K`, `H3-Max` `768p`; `Lip Sync` `5-14,8 s`.
- **Luma Ray:** T2V/I2V (`5-10 s`, silencioso, HDR/OpenEXR); `Ray 3.2 Modify` V2V (mantém duração até `20 s` e áudio original, desligar `Enhance`, `Structure 8`); `Ray 3.14` para alterar duração/loop até `18 s`.
