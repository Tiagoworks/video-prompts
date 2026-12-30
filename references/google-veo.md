# Google Veo 3.1 e Gemini Omni 1.2 Flash

Motores Google com áudio nativo integrado (`Veo 3.1` em `4`, `6` ou `8 s`; `Gemini Omni 1.2 Flash` em `3 a 15 s`, com extensão no Flow até `30 s`).

## Travas reais na Web UI (Google Flow e Gemini)

- **Veo 3.1 Lite vs. Veo 3.1 Standard (Google Flow):** o **Veo 3.1 Lite** roda fixo em **`720p`** (`4/6/8 s`, sem Extend e sem edição V2V). No **Veo 3.1 Standard**, `1080p`/`4K` ou o modo `Ingredients` (combinar até 3 imagens de sujeito/objeto/cenário) travam a duração obrigatoriamente em **`8 s`**. Para sequências acima de `8 s` no Flow, use **Save Frame -> novo Start Frame -> Scenebuilder** (linha do tempo de montagem de clipes no Flow) ou troque para **Omni 1.2 Flash**.
- **Gemini Omni 1.2 Flash:** contas grátis ficam em `3 a 10 s`; planos pagos liberam `3 a 15 s` + **Extend** (`+3 a 10 s` por rodada até `30 s`). **Ordem de fluxo obrigatória:** execute todas as edições de inserir/remover/câmera **antes** de usar `Extend`, pois estender trava edições posteriores. **First+Last Frame** trava em **`3 a 10 s`**; clipes de `11 a 15 s` aceitam no máximo `1` vídeo de referência (de `3 a 10 s` aceitam até `3` vídeos de até `3 s` + até `6` imagens).
- **Voz (`@Voice`) e referências:** `@Voice` (tag de voz cadastrada no Flow) funciona apenas no modo `Ingredients` (sujeito à trava de `8 s` no Veo 3.1; se precisar de até `15 s`, use Omni 1.2). Cite imagens/elementos em prosa natural ligando cada papel (ex.: `the woman from the first reference image`).
- **Rostos humanos reais:** ao subir foto de pessoa real identificável em regiões com restrição (ex.: UE), pode ocorrer bloqueio no Flow/Gemini; avise o usuário e ofereça **Kling 4.0** como alternativa.

## Estrutura, óptica e áudio (Veo 3.1 vs. Omni 1.2)

- **Abertura e áudio no Veo 3.1:** abra pelo **plano e movimento de câmera** (`Medium shot. Slow dolly-in...`), seguindo com sujeito, 1 ação contínua, cenário, luz motivada e áudio em 3 camadas. Em diálogos PT-BR, use dois-pontos sem aspas (`The woman in the green apron says in Brazilian Portuguese, in a warm low alto voice: Texto falado com acentos.`), posicione `(no subtitles, no captions, no on-screen text)` logo após a fala e feche com `SFX:` (contato físico visível), `Ambient noise:` (acústica do local) e `No music.`. Evite aspas extras em placas/letreiros no T2V (podem virar fala).
- **Abertura e áudio no Omni 1.2 Flash:** use prosa natural (ou verbo direto em ajustes multiturno: `Orbit the camera to a three-quarter angle, keeping the same scene and lighting`), descrevendo som em prosa fluida (**sem** `SFX:`/`Ambient noise:`, que são exclusivos do Veo 3.1).
- **Densidade:** siga `references/cinematografia-e-som.md` §1 (`35 a 90` p. em `4 s`, `45 a 130` p. em `6 a 8 s` no Veo 3.1; `80 a 220` p. em `11 a 15 s` no Omni 1.2).

## Delta exclusivo anti-IA

- **Veo 3.1:** neutralize desvio amarelo em I2V (`neutral 5600K daylight white balance`), varie timbre vocal concreto (`raspy low baritone`, `soft breathy alto`, `crisp bright tenor`), preencha sempre `Ambient noise:` (vazio gera risada/música) e use dois-pontos sem aspas na fala contra legendas queimadas.
- **Omni 1.2 Flash:** marque batidas temporais por segundo em prosa natural para evitar pose congelada no meio do clipe.

## Micro-template sintático (Veo 3.1)

> [Shot + lens + camera move]. [Subject + 1 continuous action + setting + motivated light]. [Speaker] says in Brazilian Portuguese, in a warm low alto voice: [fala PT-BR acentuada de 10-18 palavras]. (no subtitles, no captions, no on-screen text). SFX: [contato físico]. Ambient noise: [acústica do local]. No music.

## Configurações recomendadas

- **Veo 3.1:** `16:9` ou `9:16`, `4/6/8 s` (`8 s` fixo com `Ingredients`/`1080p`/`4K`; Flow Lite trava em `720p` sem Extend).
- **Gemini Omni 1.2 Flash:** `3-15 s` (grátis `3-10 s`), FLF2V `3-10 s`, base nativa `720p` (upscale `1080p/4K` em planos pagos).
