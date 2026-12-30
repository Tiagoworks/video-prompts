# Workflows de Produção, Continuidade e Decupagem

Receitas construtivas para continuidade multi-cena, I2V, FLF2V, extensão, V2V e decupagem de roteiros.

## 1. Continuidade multi-cena e eixo espacial

- **Âncora visual e literal:** em projetos multi-plano, parta de imagens-âncora estáticas limpas (`1 a 3` referências primárias de ângulos variados; acima de `3`, atribua papel único por slot, ex.: `@Image1 = apenas rosto`). **Em texto puro (T2V multi-plano)**, repita literalmente a mesma frase-âncora de personagem, figurino e luz em todos os planos:
  - `Woman in her early 30s, shoulder-length dark curly hair tied halfway back, matte olive utility jacket over cream ribbed tee, small gold hoops, soft 45-degree overcast daylight.`
- **Eixo dos 180 graus:** em diálogos campo/contracampo, fixe lado de tela, direção do olhar e marco de fundo (`Shot 1: woman on screen left looking screen right, brick bookshelf behind her. Shot 2: man on screen right looking screen left, sunlit window behind him.`), mantenha giro de cabeça até `45 degrees` e aproxime para `MCU`/`MS` para travar identidade.

## 2. Receitas por modo

- **I2V (foto para vídeo):** use quadro base nítido na proporção da saída e dedique 100% do texto a movimento do sujeito, física secundária, câmera e áudio (nos motores sonoros), preservando aparência, roupas, letreiros e arquitetura da foto. Para fotos com movimento aberto, aplique 1 movimento seguro: `locked-off tripod` com vida ambiente (luz, vapor, folhas), `subtle slow push-in` sobre retrato/produto ou paralaxe lateral mínima.
- **FLF2V (Primeiro e Último Quadro):** mantenha os 2 quadros na mesma proporção, luz e distância focal; escreva apenas a ponte física intermediária e o arco de câmera em `one continuous unbroken single-take shot` (`4-5 s` ajustes curtos; `8-10 s` transições amplas). Para troca brusca de ângulo ou grande oclusão, prefira `R2V` (`Reference-to-Video`, geração guiada por referências) ou corte seco.
- **Extensão (`Extend`):** encerre o clipe base ainda em movimento (ou com voz ativa no último segundo quando a fala continuar), inicie o texto com gatilho continuativo (`Extend`, `Continue`, `the previous video`) e descreva apenas a próxima batida. A partir de `3` clipes encadeados (ou `> 15 s` acumulados), reenvie a imagem-âncora original ou faça corte seco para manter nitidez.
- **Edição cirúrgica de vídeo (V2V):** altere 1 variável por passe.
  - **Motores imperativos (Runway Aleph 2.0, Seedance Edit):** verbo direto (`replace`, `add`, `remove`, `re-light`, `re-style`) + local espacial exato + integração de sombra/reflexo + cláusula `keep everything else unchanged`.
  - **Motores declarativos (Luma Ray 3.2 Modify V2):** descreva apenas o estado visual final pronto em afirmação positiva + cláusula de preservação.
- **Loops perfeitos:** use 1 movimento cíclico suave em `locked-off tripod` (ou o mesmo frame como primeiro e último quadro em FLF2V) e nomeie os elementos que permanecem imóveis.

## 3. Decupagem de roteiro em planos

1. Quebre cada cena em planos de `4-8 s` (ou blocos contíguos de `2-5 s` na sintaxe nativa de multi-plano: `0-3s:` Kling/Seedance; `[Shot 2] At 00:03.500` MiniMax H3; `First... then... finally...` HunyuanVideo 1.5).
2. Fatie falas longas respeitando o limite de `2,0 a 2,5` palavras/s (`references/cinematografia-e-som.md` §1), posicionando cortes na troca de falante.
3. Numere (`### Vídeo 1`, `### Vídeo 2`...), repetindo a frase-âncora em T2V e variando plano, ação e batida de fala.

## 4. Higiene de interface (Web UI)

- **Reescritores automáticos:** oriente desligar o botão de expansão/melhoria automática de prompt na interface (`Prompt Enhance`, `Prompt Extension`, `Auto-Rewrite`, `Enhance`) sempre que o prompt já estiver estruturado.
- **Idioma da UI:** os nomes de botões citados nos guias correspondem à interface em inglês e podem aparecer traduzidos em contas configuradas em português.
