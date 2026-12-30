# Prompts para Geradores de Vídeo

A `video-prompts` é uma **Skill Agent** em português do Brasil (padrão aberto `SKILL.md`) que converte pedidos casuais, fotos ou roteiros prontos em prompts de direção cinematográfica para os aplicativos e estúdios web de vídeo por IA, cobrindo **13 famílias de motores ativos (17 perfis no linter)**.

**Compactação e otimização de contexto:** esta skill usa carregamento progressivo sob demanda, mantendo o `SKILL.md` enxuto e abrindo referências apenas quando necessário, sem encher a janela de contexto.
## O que a skill entrega

- **Redação visual 100% positiva e cinematográfica:** suporte físico, lente, paralaxe, luz motivada, física de materiais, micro-sinais emocionais e 8 Grupos Globais Anti-IA (`references/cinematografia-e-som.md`), além de 8 famílias visuais (`references/estilos-de-video.md`), permitindo apenas as travas oficiais de áudio/legendas/continuidade em motores sonoros compatíveis.
- **Sintaxe nativa por motor:** prosa corrida como padrão universal, timestamps e blocos multi-plano nativos, sintaxe exata de referências (`@Image1`, `@Image 1`, `Image 1`, `@1`), bifurcação V2V (declarativo vs. imperativo) e diálogo PT-BR calibrado em `2,0 a 2,5` palavras/s.
- **Separação entre motores sonoros e silenciosos:** design de som nativo nos motores sonoros (com `SFX:`/`Ambient noise:` exclusivos do Veo 3.1) e direção 100% visual nos motores silenciosos.
- **Validação determinística (`scripts/video_prompt_lint.py`):** script Python em biblioteca padrão (zero dependências) que valida orçamento de palavras por modo/duração (`t2v`, `i2v`, `flf2v`, `v2v`, `extend`), fraseado positivo, densidade de fala, vazamento de áudio em motores mudos, idioma obrigatório, tags alienígenas e comandos/parâmetros vazados na prosa.

## Motores cobertos (13 famílias / 17 perfis no linter)

- **Google:** Veo 3.1 e Gemini Omni 1.2 Flash
- **Kling AI:** Kling 4.5 Preview e Kling 4.0 (incl. Flash)
- **Runway:** Gen-4.5, Aleph 2.0 e Act-Two
- **ByteDance:** Seedance 2.6 e 2.5
- **Alibaba:** Wan 3.0 e HappyWan Prime
- **MiniMax:** MiniMax H3 (Hailuo 3)
- **Luma:** Luma Ray 3.2 e Ray 3.14
- **Meta:** Meta Muse Video 2
- **Lightricks:** LTX-2.5 (Fast e Pro)
- **Tencent:** HunyuanVideo 1.5
- **Vidu:** Vidu Q4 Preview
- **Pika:** Pika 2.5 e Pika H3 Flex
- **PixVerse:** PixVerse V7 Preview

## Estrutura da skill

```text
video-prompts/
├── SKILL.md
├── README.md
├── LICENSE
├── scripts/
│   └── video_prompt_lint.py
└── references/
    ├── cinematografia-e-som.md
    ├── escolha-de-motor.md
    ├── estilos-de-video.md
    ├── google-veo.md
    ├── kling-e-runway.md
    ├── workflows.md
    └── sub/
        ├── meta-muse-video.md
        ├── minimax-hailuo-e-luma.md
        ├── open-source-e-alternativos.md
        ├── seedance.md
        └── wan.md
```

## Relação com outras skills

Use `video-prompts` para prompts de vídeo por IA. Para escrever prompt de imagem fixa ou de agentes, use `prompt-studio`; para gerar ou editar diretamente a imagem-âncora, use `foto-real`; para vídeo por código (HTML/GSAP/FFmpeg/Three.js), use `video-code`; para roteiros curtos verticais, use `roteiro-curto`; para textos editoriais, use `escrita-humana`.

## Licença

Distribuído sob a licença MIT por [Tiagoworks](https://github.com/Tiagoworks). Consulte [LICENSE](LICENSE).
