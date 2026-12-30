"""Regras por motor, limites de duracao, regexes e orcamentos para video_prompt_lint.py."""
from __future__ import annotations
import re
from typing import Any

# Faixas oficiais de duracao em geracao unica na Web UI (min_s, max_s, nota)
ENGINE_DURATION_LIMITS: dict[str, tuple[float, float, str]] = {
    "default": (2.0, 60.0, ""),
    "veo": (4.0, 8.0, "Veo 3.1 gera 4, 6 ou 8 s (no Flow Lite e 720p sem Extend; Ingredients/1080p/4K travam em 8 s)."),
    "omni": (3.0, 15.0, "Gemini Omni 1.2 Flash gera 3 a 15 s (gratis 3-10 s; First+Last Frame trava em 3-10 s; Extend vai ate 30 s)."),
    "kling": (3.0, 45.0, "Kling 4.5 Preview gera 3 a 45 s (4.0 vai de 3 a 30 s; 4.0 Flash de 3 a 20 s)."),
    "runway": (2.0, 10.0, "Runway Gen-4.5 gera 2 a 10 s em 720p (T2V apenas 16:9; para V2V imperativo use --engine aleph)."),
    "aleph": (2.0, 30.0, "Runway Aleph 2.0 opera em V2V mantendo a duracao do clipe de entrada (2 a 30 s)."),
    "seedance": (4.0, 30.0, "Seedance 2.6/2.5 gera e edita 4 a 30 s por passe (Edit/Extend/FLF2V travam em adaptive)."),
    "wan": (2.0, 30.0, "Wan 3.0 gera 2 a 30 s por passe (com video de entrada, entrada + saida <= 30 s)."),
    "happywan": (2.0, 45.0, "HappyWan gera 2 a 45 s por passe (Extend soma +2 a 45 s)."),
    "hailuo": (5.0, 15.0, "MiniMax H3 gera 5 a 15 s por passe (Refs 0/12; H3-Max trava em 768p)."),
    "luma": (5.0, 20.0, "Luma Ray 3.2 opera em V2V Modify ate 20 s (preserva audio); T2V/I2V vai ate 10 s silencioso."),
    "muse": (4.0, 30.0, "Meta Muse Video 2 gera 4 a 30 s em 720p fixo."),
    "vidu": (3.0, 16.0, "Vidu Q4 Preview gera 3 a 16 s em I2V/Ref2V apenas (com video de ref., trava em 4 a 15 s)."),
    "pika": (5.0, 10.0, "Pika 2.5 gera 5 ou 10 s silencioso (para audio nativo 5 a 15 s use --engine pika-h3)."),
    "pika-h3": (5.0, 15.0, "Pika H3 Flex gera 5 a 15 s com audio estereo nativo."),
    "pixverse": (3.0, 60.0, "PixVerse V7 gera 3 a 60 s por passe (demos de 60 s em 720p no Preview)."),
    "ltx": (5.0, 20.0, "LTX-2.5 Fast gera 5 a 20 s (LTX-2.5 Pro vai de 6 a 10 s)."),
    "hunyuan": (5.0, 10.0, "HunyuanVideo 1.5 gera 5, 8 ou 10 s silencioso (apenas EN/ZH)."),
}

# Tabela canonica T2V (sincronizada com references/cinematografia-e-som.md): (max_dur_s, min_words, max_words, max_chars)
BASE_DURATION_TIERS: tuple[tuple[float, int, int, int], ...] = (
    (5.0, 30, 90, 800),
    (10.0, 50, 140, 1200),
    (16.0, 80, 220, 1800),
    (30.0, 120, 340, 2800),
    (45.0, 170, 460, 3800),
    (999.0, 220, 580, 4800),
)

# Overrides apenas onde o motor tem limite estrutural distinto da tabela base
ENGINE_TIER_OVERRIDES: dict[str, tuple[tuple[float, int, int, int], ...]] = {
    "veo": ((5.0, 35, 90, 750), (999.0, 45, 130, 1000)),
    "runway": ((5.0, 25, 80, 700), (10.0, 30, 120, 1000), (999.0, 30, 150, 1000)),
    "aleph": ((999.0, 6, 120, 1000),),
    "pika": ((5.0, 6, 75, 650), (999.0, 15, 100, 800)),
    "ltx": ((5.0, 40, 130, 1000), (10.0, 45, 200, 1500), (999.0, 90, 280, 2200)),
}

SILENT_ENGINES = {"runway", "aleph", "luma", "hunyuan", "pika"}
ENGLISH_REQUIRED_ENGINES = {"hunyuan", "pika-h3"}
VEO_ONLY_AUDIO_ENGINES = {"kling", "seedance", "wan", "happywan", "hailuo", "muse", "vidu", "pika-h3", "pixverse", "ltx", "omni"}
ENGINE_ALIASES = {"minimax": "hailuo", "h3": "hailuo", "ray": "luma", "pika-h3-flex": "pika-h3", "runway-aleph": "aleph"}


def is_silent_context(engine_key: str, mode: str) -> bool:
    if engine_key == "luma" and mode == "v2v":
        return False
    return engine_key in SILENT_ENGINES


def compute_budget(engine_key: str, duration: float, mode: str = "t2v") -> tuple[int, int, int]:
    if mode in {"i2v", "flf2v", "v2v", "extend"}:
        if engine_key in {"aleph", "pika"}:
            return (6, 75, 750)
        if duration <= 10.0:
            return (20, 75, 800)
        if duration <= 20.0:
            return (25, 140, 1200)
        return (40, 220, 1800)
    tiers = ENGINE_TIER_OVERRIDES.get(engine_key, BASE_DURATION_TIERS)
    for max_dur, min_w, max_w, max_chars in tiers:
        if duration <= max_dur:
            return min_w, max_w, max_chars
    _, min_w, max_w, max_chars = tiers[-1]
    return min_w, max_w, max_chars


ALLOWED_AUDIO_NEG_RE = re.compile(
    r"^(?:no|without)\s+(?:background\s+music|bgm|music|score|synth|ambient\s+pad|soundtrack|subtitles|captions|on-screen\s+text|other\s+text|text\s+overlays?|dialogue|voiceover|speech|narration|text|watermark|crowd\s+chatter|chatter|instruments|singing|applause|laughter|traffic\s+noise|ambient\s+noise|sound\s+effects|sfx)\b",
    re.IGNORECASE,
)
ALLOWED_CONTINUITY_NEG_RE = re.compile(r"^(?:no|without)\s+(?:any\s+|jump\s+|hard\s+)?cuts\b", re.IGNORECASE)

FORBIDDEN_NEGATIONS_EN_RE = re.compile(
    r"(?<!\w)(?:no|don't|do\s+not|without|avoid|never|exclude|omit)\s+(?:background\s+)?[A-Za-zÀ-ÖØ-öø-ÿ]{2,}",
    re.IGNORECASE,
)
FORBIDDEN_NEGATIONS_PT_RE = re.compile(
    r"(?<!\w)(?:sem(?!\s+(?:serifa|brilho|emenda)\b)|evite|n[aã]o\s+(?:coloque|use|adicione|mostre|inclua|gere|deixe))\s+[A-Za-zÀ-ÖØ-öø-ÿ]{2,}",
    re.IGNORECASE,
)
FP_DEFECT_RE = re.compile(
    r"\b(?:remove|eliminate|strip|get\s+rid\s+of|remova|remover|elimine|tire)\s+"
    r"(?:[a-z\u00c0-\u00ff0-9,'-]+\s+){0,6}"
    r"(?:noise|flicker|jitter|blur|artifacts?|banding|grain|glare|morphing|distortion|watermarks?|subtitles|"
    r"ru[ií]do|tremor|desfoque|artefatos?|gr[aã]o|reflexos?|distor[cç][aã]o|legendas?)\b",
    re.IGNORECASE,
)
PT_SIGNAL_RE = re.compile(
    r"\b(?:c[aâ]mera|ilumina[cç][aã]o|plano|cena|lente|movimento|sujeito|fundo|rosto|m[aã]o|balc[aã]o|com|para|uma|parque|rua|mesa|janela|luz|sombra)\b",
    re.IGNORECASE,
)
PT_PREP_RE = re.compile(
    r"^no\s+(?:centro|topo|fundo|meio|canto|lado|alto|ch[aã]o|papel|quadro|rosto|olho|cabelo|ombro|pesco[cç]o|"
    r"corpo|bra[cç]o|peito|bolso|cen[aá]rio|horizonte|c[eé]u|mar|rio|lago|ar|solo|asfalto|cimento|concreto|barro|"
    r"gramado|mato|muro|teto|piso|corredor|quarto|est[uú]dio|ambiente|balc[aã]o|prato|copo|vidro|espelho|carro|"
    r"banco|sof[aá]|tecido|metal|madeira|gelo|fogo|escuro|claro|sol|vento|foco|corte|parque|jardim|escrit[oó]rio|"
    r"celular|monitor|livro|mesmo|fim|final|in[ií]cio|ponto|estilo|modo)\b",
    re.IGNORECASE,
)
INVISIBLE_SPACE_RE = re.compile(r"[\u00a0\u200b\ufeff]")
LEAKED_FLAG_RE = re.compile(r"(?<!\S)--(?:ar|seed|fps|negative|duration|ratio|resolution|motion|cfg|no)\b", re.IGNORECASE)
LEAKED_API_COMMAND_RE = re.compile(r"\b(?:generate_audio|enhancePrompt|prompt_extend|negative_prompt|aspect_ratio|duration_seconds|cfg_scale|is_rec|integrated_multimodal_description|overall_soundscape)\b\s*[:=]|\b(?:seed|fps|cfg|motion_bucket)\s*=\s*[A-Za-z0-9._-]+", re.IGNORECASE)
LEAKED_TECH_PARAM_RE = re.compile(
    r"(?<!\w)(?:16:9|9:16|21:9|4:3|3:4|1:1|1080p|720p|480p|4k|8k|(?:24|30|60|120)\s*fps)\b",
    re.IGNORECASE,
)
BUREAUCRATIC_LABEL_RE = re.compile(
    r"(?im)^\s*(?:Prompt|Scene\s+description|Camera|Subject|Sujeito|Action|A[çc][aã]o|Lighting|Ilumina[çc][aã]o|Style|Estilo|Environment|Ambiente|Audio|[ÁA]udio)\s*:"
)
SILENT_AUDIO_LEAK_RE = re.compile(
    r"\b(?:SFX|Ambient\s+noise|AUDIO|Sound|Voiceover|Dialogue)\s*:|\b(?:no\s+music|no\s+background\s+music|no\s+dialogue|no\s+score)\b",
    re.IGNORECASE,
)
VEO_AUDIO_LABEL_RE = re.compile(r"\b(?:SFX|Ambient\s+noise)\s*:", re.IGNORECASE)
VEO_LEGACY_TAG_RE = re.compile(r"<(?:FIRST_FRAME|LAST_FRAME|IMAGE_REF_\d+|VIDEO_REF_\d+)>|\[(?:SFX|AUDIO|DIALOGUE)\s*:", re.IGNORECASE)

QUOTED_SPEECH_RE = re.compile(r'["\u201c]([^"\u201d]{2,})["\u201d]')
SIGN_TEXT_CTX_RE = re.compile(
    r"\b(?:spelling|reads?|reading|lettering|sign|neon|logo|text|placa|letreiro|dizendo|"
    r"showing|displaying|engraved|printed|labeled|captioned|written|title\s+card|"
    r"letters?\s+(?:say|read|spell|showing))\s*[:\-]?\s*$",
    re.IGNORECASE,
)
COLON_SPEECH_RE = re.compile(
    r"(?:\bin\s+(?:Brazilian\s+)?Portuguese\b[^:\n.!?]{0,35}|\b(?:says?|speaks?|whispers?|shouts?|fala|diz)\b[^:\n.!?]{0,35}):\s*([^\n\"\{\u201c]{2,}?)(?=\s+(?:SFX:|Ambient\s+noise:|AUDIO:|Sound:|No\s+music)|[.!?](?:\s|$)|$)",
    re.IGNORECASE,
)
SEEDANCE_SPEECH_RE = re.compile(r"\{([^{}\n]{2,})\}")
SHOT_SPLIT_RE = re.compile(r"(?im)^\s*(?:\*\*)?(?:plano|shot|cena)\s+\d+[:.\-\s]*")

LTX_ALIEN_SYNTAX_RE = re.compile(r"(?:@(?:Image|Video|Audio|subject)\d+\b|\[Shot\s+\d+\]|\b\d+\s*-\s*\d+\s*s\s*:)", re.IGNORECASE)
AT_MEDIA_TAG_RE = re.compile(r"@(?:Image|Video|Audio)\s*\d+\b", re.IGNORECASE)
KLING_BEAT_RANGE_RE = re.compile(r"\b(\d+)\s*-\s*(\d+)\s*s\s*:", re.IGNORECASE)
KLING_BEAT_END_RE = re.compile(r"\b\d+\s*s?\s*-\s*end\s*:", re.IGNORECASE)
H3_RANGE_TIMESTAMP_RE = re.compile(r"\[\s*\d+\s*s?\s*-\s*\d+\s*s?\s*\]", re.IGNORECASE)
RUNWAY_CMD_START_RE = re.compile(r"(?:^|[.!?]\s+)(?:add|remove|replace|delete)\s+[A-Za-z]+", re.IGNORECASE)
VIDU_DEPRECATED_SUBJECT_RE = re.compile(r"@subject\d+\b", re.IGNORECASE)
PLACEBO_OPTICS_RE = re.compile(
    r"\b(?:180[- ]degree\s+shutter|45[- ]degree\s+shutter|high\s+shutter\s+speed|phantom\s+1000\s*fps|1000\s*fps|"
    r"kodak\s+vision3|gate\s+weave|negative\s+fill|\d{3,4}\s*nits|st\s*2084|bt\.?2020|"
    r"unretouched|photorealistic|hyper[- ]?realistic|masterpiece|flawless|ultra[- ]?detailed|"
    r"piercing\s+eyes|pores\s+everywhere|(?:IMG|DSC)_\d+\.(?:HEIC|JPG|JPEG|CR2))\b",
    re.IGNORECASE,
)
