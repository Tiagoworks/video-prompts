# Kling AI (4.5 Preview / 4.0) e Runway (Gen-4.5 / Aleph 2.0 / Act-Two)

## Kling AI (`4.5 Preview` até `45 s`; `4.0` até `30 s`; `4.0 Flash` até `20 s`)

- **Abertura e relógio de batidas:** abra com **Sujeito + Ação + Cenário** (ou `One continuous unbroken single-take shot.` para tomada contínua). Em multi-plano ou viradas temporais, cubra **toda** a duração com intervalos contíguos (`0-5s:`, `5-10s:`, `10s-end:`). Para estender um clipe pronto, use `Extend` na UI descrevendo apenas a próxima batida.
- **Referências e travas da Web UI:** no **Kling 4.0**, `Omni Reference` (modo unificado de referências multimodais: até `15` arquivos combinados, sendo `10` imagens, `5` vídeos até `30 s` totais, `3` vozes e `7` *elements* [entidades reutilizáveis de personagem/objeto/cenário], citados como `@Image1`, `@Video1`, `@Element1`, `@Voice1`) e `Keyframes` (quadros-chave intermediários/iniciais-finais, até `10` imagens) são **mutuamente exclusivos**. **Critério de escolha:** use `Omni Reference` para manter identidade, voz ou produto em planos livres; use `Keyframes` quando já existirem quadros exatos de início/fim para ligar por ponte visual. O **4.0 Flash** trava em `720p` SDR (Standard Dynamic Range, `3 a 20 s`); o **4.5 Preview** gera `3 a 45 s` em `480p Draft -> 1080p` (sem 4K).
- **Áudio nativo e PT-BR oficial:** Kling 4.0/4.5 suportam **português oficialmente** entre os 9 idiomas de lip-sync (com vinculação de voz por *Character Element*). Escreva o som em prosa natural e feche com `no background music, no subtitles, no on-screen text` quando quiser som diegético puro.
- **Delta exclusivo anti-IA (Kling):** no **4.0**, combata pele cerosa com textura real (`natural matte skin, visible pores`), migre cenas com **água realista** para o **4.5 Preview**, trave tripé contra `camera drift` (deriva involuntária de câmera) e suba 3 ângulos no `Omni Reference` contra deriva facial; no **4.5 Preview**, peça ritmo real (`brisk real-time speed`) contra lentidão forçada.

**Micro-template sintático (Kling 4.0 / 4.5):**
> [Subject + physical action + setting + motivated light]. [Camera framing and move]. [Speaker] speaks naturally in Brazilian Portuguese: "[fala PT-BR com acentos]". [Natural action sounds and room ambience], no background music, no subtitles.

## Runway (Gen-4.5, Aleph 2.0 e Act-Two)

- **Geração silenciosa (100% visual):** `Gen-4.5` (`2 a 10 s`) e `Aleph 2.0` (`2 a 30 s`, mantendo a duração do clipe de entrada em V2V) geram vídeo mudo; escreva 100% visual.
- **Gen-4.5 (prosa curta e positiva):** escreva 1 a 2 frases diretas (teto de `1.000` caracteres; inglês para máxima consistência). Para câmera fixa, use `locked-off tripod camera, camera remains still`. Em I2V, abra pela câmera (`The camera [motion] as the subject [action]`). **Travas web:** saída em `720p`; T2V gera **apenas `16:9`** (`9:16` e `1:1` só destravam em I2V); não possui FLF2V nativo. Para encadear clipes acima de `10 s`, use o botão **"Use"** abaixo do clipe gerado.
- **Aleph 2.0 (V2V imperativo):** abra obrigatoriamente com verbo direto (`Remove`, `Replace`, `Add`, `Change`, `Swap`, `Re-light`, `Re-style`) + alvo espacial exato + cláusula `Keep the subject, camera movement, lighting, and everything else completely unchanged.`.
- **Act-Two:** enquadre 1 sujeito da cintura para cima para transferir expressões, gestos e áudio de um vídeo-guia sobre um retrato.
- **Delta exclusivo anti-IA (Runway):** no **Aleph 2.0**, remova sempre o objeto **e sua sombra fantasma** alterando apenas 1 variável por passe.

**Micro-templates sintáticos (Runway Gen-4.5 I2V / Aleph 2.0 V2V):**
> Locked-off tripod camera holds still as [subject performs 1 clear physical motion] while [secondary motion and light stay coherent].
> Remove [objeto exato e sua sombra no local], reconstructing [superfície limpa atrás]. Keep the subject, wardrobe, lighting, and camera movement completely unchanged.

## Configurações recomendadas

- **Kling AI:** `4.0` (`3-30 s`), `4.5 Preview` (`3-45 s`, `480p Draft -> 1080p`), `4.0 Flash` (`3-20 s`, `720p` SDR).
- **Runway:** `Gen-4.5` (`2-10 s`, `720p`, T2V só `16:9`, sem FLF2V); `Aleph 2.0` (V2V mantendo duração de `2-30 s` do clipe).
