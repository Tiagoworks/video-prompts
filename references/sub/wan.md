# Alibaba Wan 3.0 e HappyWan Prime

## Alibaba Wan 3.0 (`2 a 30 s`, 30 fps)

- **Abertura e referências sem `@`:** abra com **Sujeito + Cenário + Ação** e cite ativos por índice sem `@` (`Image 1`, `Video 1`, `Audio 1`; até `10` imagens, `5` vídeos `<= 15 s` e `5` áudios `<= 15 s`).
- **Travas reais na Web UI:** **Referências** e **First+Last Frame** são mutuamente exclusivos (**critério:** use `Referências` para manter rosto/produto em planos livres; use `First+Last Frame` para transição travada entre quadros já prontos). Ao enviar vídeo de entrada, respeite **`duração_entrada + duração_saída <= 30 s`**. Não há `Extend` nativo no Wan 3.0: para estender, exporte o último frame e anime em I2V.
- **Câmera, multi-plano e áudio:** em aproximações (`push-in`/`zoom-in`), declare o enquadramento final desejado. Em multi-plano, use `Shot 1 [0-5s]` e corte nomeado (`Hard cut to Shot 2 [5-12s]`). Para diálogos PT-BR, o suporte no Wan 3.0 é básico (prefira **HappyWan Prime** para PT-BR nativo); escreva falas entre aspas (`Image 1 says in Brazilian Portuguese: "..."`) e feche com `No background music, no subtitles.`.
- **Delta exclusivo anti-IA (Wan 3.0):** o áudio nativo tende a sair baixo (`-6 a -9 dB`), então aproxime a fonte sonora/foley em primeiro plano no prompt (e aplique ganho de `+6 a +9 dB` na pós-produção, fora do prompt); fixe o olhar do sujeito até o último frame (tende a virar o rosto no fim do I2V) e declare distância fixa ao pedir `handheld` (tende a fechar zoom).

**Micro-template sintático (Wan 3.0):**
> Keep the face and outfit from Image 1. The woman sits by a cafe window calmly scrolling a matte black phone while warm afternoon sunlight lights the wooden table. Medium over-the-shoulder shot on a 50mm lens ending on her relaxed nod while keeping her eyes forward. Close clear phone tap on wood and gentle cafe murmur, no background music, no subtitles.

## HappyWan Prime (`2 a 45 s`, 24 fps, PT-BR nativo)

- **Referências e travas web:** usa `@Image 1`, `@Video 1`, `@Audio 1` com espaço (até `50` imagens, `10` vídeos `<= 45 s`, `10` áudios `<= 45 s`, teto de `70` arquivos; mutuamente exclusivo com First+Last Frame). `Edit` trava proporção em `adaptive` e mantém a duração do vídeo enviado; `Extend` soma `+2 a 45 s` (antes, depois ou bidirecional).
- **Texto curto e diálogo PT-BR:** textos curtos em tela funcionam bem com marcação temporal e aspas (`At one second, bold white sans-serif text reads "DIA 3"`). Falas em português aceitam sotaques regionais (`She speaks in Brazilian Portuguese: "Texto com acentos."`).
- **Delta exclusivo anti-IA (HappyWan):** evite lente olho-de-peixe (gera vinheta azul nos cantos) e ancore 2 marcos de fundo em closes.

## Configurações recomendadas

- **Wan 3.0:** `2-30 s`, `480p/720p/1080p`, desligar expansor automático em prompts detalhados.
- **HappyWan Prime:** `2-45 s`, `480p/720p/1080p`, `Extend` antes/depois/bidirecional.
