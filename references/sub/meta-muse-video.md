# Meta Muse Video 2

Gera vídeos de `4 a 30 s` (**travado em `720p`** nas 6 proporções, áudio nativo priorizando inglês) com até `20` imagens, `5` vídeos (`<= 30 s` totais) e `5` áudios, usando tags case-sensitive (`@Image1`, `@Video1`, `@Audio1`).

## Estrutura nativa em 5 blocos, retargeting 3D e extensão

- **Abertura por gênero/formato:** estruture na ordem nativa do Muse 2: `1. Gênero/formato + quem -> 2. Look/textura + câmera -> 3. Regras de som/diálogo -> 4. Batidas temporais -> 5. Fechamento (estado/enquadramento final de assentamento + trava de áudio original quando for edição)`. Não use rótulos `SFX:`/`Ambient noise:` do Veo nem blocos `0-5s:` do Kling.
- **Retargeting 3D (transferir movimento e câmera de um vídeo-guia para outro personagem) e previs (pré-visualização 3D simplificada):** abra com `Follow the camera, positions and timing of @Video1`, mapeando blocos geométricos em materiais e sujeitos reais com prioridade às proporções de `@Image1`.
- **Embalagens e I2V:** preserva bem rótulos e geometria de produtos quando fornecidos no quadro inicial ou em `@Image1`.
- **Extensão (`Continue`):** estenda em blocos de `8 a 10 s` a partir do último quadro (mesma proporção), citando o clipe anterior como `the previous video` e escrevendo `Hard cut to` apenas quando quiser corte seco.
- **Áudio:** falas entre aspas identificando quem fala; em edições, termine com `Keep @Video1's original audio unchanged.` ou `Keep the audio from @Audio1 unchanged.` quando quiser travar a trilha enviada.

## Delta exclusivo anti-IA (Muse 2)

- Em `15 a 30 s`, instrua `Say each quoted line just ONCE in its allotted interval` (evita loop de fala), dê tarefa física às mãos antes da fala e peça atraso humano de enquadramento (`framing responds a fraction late`) contra câmera onisciente.

## Micro-template sintático

> Clean 3D previs footage matching the full-body stride of @Video1 onto the character from @Image1. Matte neutral studio floor with soft overhead lighting and a steady three-quarter tracking camera. Natural rhythmic footsteps on the studio floor, no music, no dialogue, no subtitles. The character walks steadily forward across the cyclorama with grounded weight transfer and crisp foot contact on every step, settling to a balanced stop at center frame.

## Configurações recomendadas

- **Meta Muse Video 2:** `4-30 s` (padrão `10 s` para máxima aderência), **`720p` fixo**, mesma proporção do vídeo de entrada em extensões.
