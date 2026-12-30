#!/usr/bin/env python3
"""Linter deterministico de prompts para geradores de video por IA (stdlib).

Valida prosa visual em EN/PT-BR (fala estimada em 2,5 palavras/s como referencia),
orcamentos sincronizados com references/cinematografia-e-som.md e travas reais de Web UI.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from video_prompt_rules import (
    ALLOWED_AUDIO_NEG_RE,
    ALLOWED_CONTINUITY_NEG_RE,
    AT_MEDIA_TAG_RE,
    BASE_DURATION_TIERS,
    BUREAUCRATIC_LABEL_RE,
    COLON_SPEECH_RE,
    ENGINE_ALIASES,
    ENGINE_DURATION_LIMITS,
    ENGINE_TIER_OVERRIDES,
    ENGLISH_REQUIRED_ENGINES,
    FORBIDDEN_NEGATIONS_EN_RE,
    FORBIDDEN_NEGATIONS_PT_RE,
    FP_DEFECT_RE,
    H3_RANGE_TIMESTAMP_RE,
    INVISIBLE_SPACE_RE,
    KLING_BEAT_END_RE,
    KLING_BEAT_RANGE_RE,
    LEAKED_API_COMMAND_RE,
    LEAKED_FLAG_RE,
    LEAKED_TECH_PARAM_RE,
    LTX_ALIEN_SYNTAX_RE,
    PLACEBO_OPTICS_RE,
    PT_PREP_RE,
    PT_SIGNAL_RE,
    QUOTED_SPEECH_RE,
    RUNWAY_CMD_START_RE,
    SEEDANCE_SPEECH_RE,
    SHOT_SPLIT_RE,
    SIGN_TEXT_CTX_RE,
    SILENT_AUDIO_LEAK_RE,
    SILENT_ENGINES,
    VEO_AUDIO_LABEL_RE,
    VEO_LEGACY_TAG_RE,
    VEO_ONLY_AUDIO_ENGINES,
    VIDU_DEPRECATED_SUBJECT_RE,
    compute_budget,
    is_silent_context,
)

def read_input(path_arg: str) -> str:
    if path_arg == "-":
        return sys.stdin.read()
    path = Path(path_arg)
    if not path.is_file():
        raise FileNotFoundError(f"Arquivo nao encontrado: {path_arg}")
    return path.read_text(encoding="utf-8")


def word_count(text: str) -> int:
    return len(re.findall(r"[A-Za-zÀ-ÖØ-öø-ÿ0-9]+(?:[-'][A-Za-zÀ-ÖØ-öø-ÿ0-9]+)*", text))


def normalize_invisibles(text: str) -> str:
    return text.replace("\u00a0", " ").replace("\u200b", "").replace("\ufeff", "")


def split_shots(text: str) -> list[str]:
    if SHOT_SPLIT_RE.search(text):
        return [p.strip() for p in SHOT_SPLIT_RE.split(text) if word_count(p) >= 5]
    blocks = [b.strip() for b in re.split(r"\n\s*\n+", text.strip()) if word_count(b) >= 5]
    return blocks if len(blocks) > 1 else [text.strip()]


def extract_speech_segments(shot: str) -> list[str]:
    segments: list[str] = []
    for m in QUOTED_SPEECH_RE.finditer(shot):
        ctx = shot[max(0, m.start() - 45) : m.start()]
        if SIGN_TEXT_CTX_RE.search(ctx):
            continue
        segments.append(m.group(1))
    for m in SEEDANCE_SPEECH_RE.finditer(shot):
        segments.append(m.group(1))
    for m in COLON_SPEECH_RE.finditer(shot):
        seg = m.group(1).strip()
        if seg and seg not in segments:
            segments.append(seg)
    return segments


def strip_speech(text: str) -> str:
    cleaned = QUOTED_SPEECH_RE.sub(" ", text)
    cleaned = SEEDANCE_SPEECH_RE.sub(" ", cleaned)
    return COLON_SPEECH_RE.sub(" ", cleaned)


def find_forbidden_negations(text: str, engine_key: str, mode: str) -> list[str]:
    visual_only = strip_speech(text)
    is_pt_prompt = len(PT_SIGNAL_RE.findall(visual_only)) >= 2
    silent = is_silent_context(engine_key, mode)
    hits: list[str] = [m.group(0) for m in FORBIDDEN_NEGATIONS_PT_RE.finditer(visual_only)]

    for m in FORBIDDEN_NEGATIONS_EN_RE.finditer(visual_only):
        phrase = m.group(0)
        low = phrase.lower()
        if (is_pt_prompt and low.startswith("no ")) or PT_PREP_RE.match(phrase):
            continue
        if ALLOWED_CONTINUITY_NEG_RE.match(visual_only[m.start() :]):
            continue
        if not silent and ALLOWED_AUDIO_NEG_RE.match(visual_only[m.start() :]):
            continue
        hits.append(phrase)
    return hits


def check_engine_rules(text: str, engine_key: str, duration: float, mode: str) -> list[dict[str, Any]]:
    visual_only = strip_speech(text)
    extra: list[dict[str, Any]] = []
    silent = is_silent_context(engine_key, mode)

    if engine_key != "default" and engine_key in ENGINE_DURATION_LIMITS:
        min_s, max_s, note = ENGINE_DURATION_LIMITS[engine_key]
        if engine_key == "luma" and mode in {"t2v", "i2v"} and duration > 10.0:
            extra.append({"code": "DURATION_OUT_OF_RANGE", "severity": "FAIL", "message": f"--duration={duration:g}s fora da janela web de luma/{mode} (5-10s). {note}".strip()})
        elif duration < min_s or duration > max_s:
            extra.append({"code": "DURATION_OUT_OF_RANGE", "severity": "FAIL", "message": f"--duration={duration:g}s fora da janela web de {engine_key} ({int(min_s)}-{int(max_s)}s). {note}".strip()})

    if engine_key == "vidu" and mode == "t2v":
        extra.append({"code": "VIDU_Q4_NO_T2V", "severity": "FAIL", "message": "Vidu Q4 Preview opera em I2V/Ref2V (sem T2V puro); forneca imagem base ou troque de motor."})

    if engine_key in ENGLISH_REQUIRED_ENGINES and len(PT_SIGNAL_RE.findall(visual_only)) >= 2:
        extra.append({"code": "ENGLISH_REQUIRED_ENGINE", "severity": "FAIL", "message": f"{engine_key} exige direcao visual em ingles (mantendo apenas falas/letreiros no idioma alvo)."})

    api_cmds = LEAKED_API_COMMAND_RE.findall(visual_only)
    if api_cmds:
        extra.append({"code": "LEAKED_API_COMMAND", "severity": "FAIL", "message": "Comando/parametro de API vazou no prompt; remova e use apenas prosa de Web UI.", "samples": api_cmds[:5]})

    leaked = LEAKED_FLAG_RE.findall(visual_only)
    if leaked:
        extra.append({"code": "LEAKED_EXTERNAL_FLAG", "severity": "FAIL", "message": "Parametro externo ('--flag') vazou na prosa; mova para Configuracoes recomendadas.", "samples": leaked[:5]})

    tech_hits = LEAKED_TECH_PARAM_RE.findall(visual_only)
    if tech_hits:
        extra.append({"code": "LEAKED_TECH_PARAM", "severity": "WARN", "message": "Proporcao/resolucao/fps na prosa; mova para Configuracoes recomendadas.", "samples": tech_hits[:5]})

    label_hits = [m.group(0).strip() for m in BUREAUCRATIC_LABEL_RE.finditer(visual_only)]
    if label_hits:
        extra.append({"code": "BUREAUCRATIC_LABEL", "severity": "WARN", "message": "Rotulo burocratico de ficha detectado; converta em prosa cinematografica fluida.", "samples": label_hits[:5]})

    if silent:
        audio_hits = SILENT_AUDIO_LEAK_RE.findall(visual_only)
        if audio_hits:
            extra.append({"code": "SILENT_ENGINE_AUDIO_LEAK", "severity": "FAIL", "message": f"Motor silencioso ({engine_key}/{mode}) recebeu bloco ou trava de audio; mantenha 100% visual.", "samples": audio_hits[:5]})

    if engine_key in VEO_ONLY_AUDIO_ENGINES:
        veo_audio_hits = VEO_AUDIO_LABEL_RE.findall(visual_only)
        if veo_audio_hits:
            extra.append({"code": "VEO_AUDIO_LABEL_LEAK", "severity": "FAIL", "message": f"Rotulos 'SFX:'/'Ambient noise:' sao convencao exclusiva do Veo 3.1; em {engine_key} descreva o som na sintaxe nativa.", "samples": veo_audio_hits[:5]})

    if engine_key in {"veo", "omni"}:
        veo_tags = VEO_LEGACY_TAG_RE.findall(visual_only)
        if veo_tags:
            extra.append({"code": "VEO_LEGACY_TAG", "severity": "FAIL", "message": "Veo 3.1/Omni usa prosa natural em vez de tags XML antigas.", "samples": veo_tags[:5]})

    if engine_key == "veo":
        for m in QUOTED_SPEECH_RE.finditer(text):
            ctx = text[max(0, m.start() - 50) : m.start()]
            if not SIGN_TEXT_CTX_RE.search(ctx) and re.search(r"\b(?:says?|speaks?|whispers?|shouts?|fala|diz|Portuguese|voice)\b", ctx, re.IGNORECASE):
                extra.append({"code": "VEO_QUOTED_SPEECH", "severity": "WARN", "message": "No Veo 3.1, evite aspas duplas na fala (podem queimar legendas na tela); use dois-pontos sem aspas.", "samples": [m.group(0)[:45]]})
                break

    if engine_key == "seedance":
        if re.search(r"\bmusic\b", visual_only, re.IGNORECASE):
            extra.append({"code": "SEEDANCE_PINK_ELEPHANT_MUSIC", "severity": "FAIL", "message": "No Seedance, escrever 'music' (mesmo em 'no music') pode disparar trilha sonora; use 'dry quiet room tone' sem a palavra 'music'."})
        if re.search(r"[()【】]", visual_only):
            extra.append({"code": "SEEDANCE_FORBIDDEN_BRACKETS", "severity": "WARN", "message": "No Seedance, omita '()' e '【】' (use '{fala}' para dialogo e '<SFX>' para efeitos sonoros)."})

    if not (engine_key == "aleph" or (engine_key == "seedance" and mode == "v2v")):
        fp_hits = [m.group(0) for m in FP_DEFECT_RE.finditer(visual_only)]
        if fp_hits:
            extra.append({"code": "FALSE_POSITIVE_DEFECT_LIST", "severity": "FAIL", "message": "Comando de remocao de defeito detectado; descreva diretamente o estado final limpo.", "samples": fp_hits[:5]})

    placebo_hits = PLACEBO_OPTICS_RE.findall(visual_only)
    if placebo_hits:
        extra.append({"code": "PLACEBO_OPTICS", "severity": "WARN", "message": "Jargao tecnico/placebo na prosa; descreva o efeito optico observavel.", "samples": placebo_hits[:5]})

    if engine_key == "ltx":
        alien_hits = LTX_ALIEN_SYNTAX_RE.findall(visual_only)
        if alien_hits:
            extra.append({"code": "LTX_ALIEN_SYNTAX", "severity": "FAIL", "message": "LTX-2.5 usa prosa corrida sem tags de outros motores (@Image1, [Shot 1], 0-3s:).", "samples": alien_hits[:5]})

    if engine_key in {"wan", "vidu"}:
        at_hits = AT_MEDIA_TAG_RE.findall(visual_only)
        if at_hits:
            expected = "'Image 1' (sem @)" if engine_key == "wan" else "'@1', '@2'"
            extra.append({"code": "ALIEN_TAG_SYNTAX", "severity": "FAIL", "message": f"{engine_key} nao usa tags '@Image1'; use {expected}.", "samples": at_hits[:5]})

    if engine_key in {"veo", "omni", "hailuo", "wan", "muse"}:
        beat_alien = KLING_BEAT_RANGE_RE.findall(visual_only)
        if beat_alien:
            extra.append({"code": "ALIEN_BEAT_SYNTAX", "severity": "FAIL", "message": f"Intervalos '0-5s:' sao convencao de Kling/Seedance; use a sintaxe nativa de {engine_key}."})

    if engine_key in {"kling", "seedance"}:
        beat_matches = KLING_BEAT_RANGE_RE.findall(visual_only)
        if beat_matches and not KLING_BEAT_END_RE.search(visual_only):
            max_end = max(int(end) for _, end in beat_matches)
            gap = duration - max_end
            if gap >= 5:
                extra.append({"code": "BEAT_CLOCK_MISMATCH", "severity": "FAIL", "message": f"Batidas param em {max_end}s num plano de {duration:g}s (folga de {gap:.1f}s). Cubra ate {int(duration)}s ou use '{max_end}s-end:'."})
            elif gap >= 2:
                extra.append({"code": "BEAT_CLOCK_MISMATCH", "severity": "WARN", "message": f"Batidas param em {max_end}s para --duration={duration:g}s. Considere cobrir toda a duracao."})

    if engine_key == "hailuo":
        range_hits = H3_RANGE_TIMESTAMP_RE.findall(visual_only)
        if range_hits:
            extra.append({"code": "H3_RANGE_TIMESTAMP", "severity": "FAIL", "message": "MiniMax H3 usa cortes pontuais ('[Shot 1]' e '[Shot 2] At 00:05.000').", "samples": range_hits[:5]})

    if engine_key == "runway":
        cmd_hits = [m.group(0).strip() for m in RUNWAY_CMD_START_RE.finditer(visual_only)]
        if cmd_hits:
            extra.append({"code": "RUNWAY_COMMAND_EDIT", "severity": "WARN", "message": "Verbo imperativo em Gen-4.5 (use --engine aleph para V2V imperativo; em Gen-4.5 descreva o estado positivo).", "samples": cmd_hits[:5]})

    if engine_key == "vidu":
        vidu_old_hits = VIDU_DEPRECATED_SUBJECT_RE.findall(visual_only)
        if vidu_old_hits:
            extra.append({"code": "VIDU_DEPRECATED_SUBJECT_SYNTAX", "severity": "FAIL", "message": "Vidu Q4 usa marcacao numerica oficial (@1, @2).", "samples": vidu_old_hits[:5]})

    return extra


def emit_error(message: str, source: str, as_json: bool) -> int:
    if as_json:
        print(json.dumps({"status": "ERROR", "error": message, "source": source}, ensure_ascii=False, indent=2))
    else:
        print(f"ERRO: {message}", file=sys.stderr)
    return 2


def lint_text(raw_text: str, engine: str | None = None, duration: float = 8.0, mode: str = "t2v", anchor: str | None = None, source: str = "-") -> dict[str, Any]:
    if not raw_text.strip():
        return {"status": "FAIL", "error": "Entrada vazia.", "source": source, "fail_count": 1, "warn_count": 0, "findings": []}

    findings: list[dict[str, Any]] = []
    if INVISIBLE_SPACE_RE.search(raw_text):
        findings.append({"code": "INVISIBLE_SPACE", "severity": "WARN", "message": "Espaco invisivel (U+00A0/U+200B/BOM) detectado; normalize para espaco simples."})

    text = normalize_invisibles(raw_text)
    raw_engine = (engine or "default").lower()
    engine_key = ENGINE_ALIASES.get(raw_engine, raw_engine)
    if engine_key not in ENGINE_DURATION_LIMITS:
        engine_key = "default"
    mode_key = (mode or "t2v").lower()
    min_w, max_w, max_chars = compute_budget(engine_key, duration, mode_key)
    shots = split_shots(text)
    wc, cc = word_count(text), len(text.strip())

    if len(shots) == 1:
        if wc < min_w:
            findings.append({"code": "UNDER_BUDGET", "severity": "WARN", "message": f"Prompt com {wc} palavras (abaixo do minimo {min_w} para {engine_key}/{mode_key} em {duration:g}s)."})
        if wc > max_w:
            findings.append({"code": "OVER_WORD_BUDGET", "severity": "FAIL", "message": f"Prompt com {wc} palavras (acima do teto {max_w} para {engine_key}/{mode_key} em {duration:g}s)."})
        if cc > max_chars:
            findings.append({"code": "OVER_CHAR_BUDGET", "severity": "FAIL", "message": f"Prompt com {cc} caracteres (acima do teto {max_chars} para {engine_key}/{mode_key} em {duration:g}s)."})
    else:
        for idx, shot in enumerate(shots, start=1):
            swc, scc = word_count(shot), len(shot.strip())
            if swc > max_w:
                findings.append({"code": "SHOT_OVER_BUDGET", "severity": "FAIL", "message": f"Plano {idx} com {swc} palavras (acima do teto {max_w} para {engine_key}/{mode_key} em {duration:g}s)."})
            if scc > max_chars:
                findings.append({"code": "SHOT_OVER_CHAR_BUDGET", "severity": "FAIL", "message": f"Plano {idx} com {scc} caracteres (acima do teto {max_chars} para {engine_key}/{mode_key} em {duration:g}s)."})

    neg_hits = find_forbidden_negations(text, engine_key, mode_key)
    if neg_hits:
        findings.append({"code": "FORBIDDEN_NEGATION", "severity": "FAIL", "message": f"Negacao detectada ({len(neg_hits)}x). Descreva positivamente o que aparece na cena.", "samples": neg_hits[:5]})

    findings.extend(check_engine_rules(text, engine_key, duration, mode_key))

    speech_words_total = 0
    max_shot_speech_s = 0.0
    for idx, shot in enumerate(shots, start=1):
        shot_dialogues = extract_speech_segments(shot)
        shot_sw = sum(word_count(d) for d in shot_dialogues)
        speech_words_total += shot_sw
        shot_dur_s = round(shot_sw / 2.5, 2)
        if shot_dur_s > max_shot_speech_s:
            max_shot_speech_s = shot_dur_s
        if shot_dialogues and shot_dur_s > duration:
            prefix = f"Plano {idx}: fala" if len(shots) > 1 else "Fala"
            findings.append({"code": "DIALOGUE_TOO_LONG", "severity": "FAIL", "message": f"{prefix} estimada em {shot_dur_s}s ({shot_sw} palavras @ 2.5 p/s), excedendo --duration={duration:g}s."})

    if is_silent_context(engine_key, mode_key) and speech_words_total > 0:
        findings.append({"code": "SILENT_ENGINE_SPEECH_LEAK", "severity": "FAIL", "message": f"Motor silencioso ({engine_key}/{mode_key}) recebeu fala/dialogo ({speech_words_total} palavras); mantenha 100% visual."})

    missing_anchor_shots: list[int] = []
    if anchor:
        norm_anchor = normalize_invisibles(anchor)
        missing_anchor_shots = [idx for idx, shot in enumerate(shots, start=1) if norm_anchor not in shot]
        if missing_anchor_shots:
            findings.append({"code": "ANCHOR_MISSING", "severity": "FAIL", "message": f"Frase-ancora ausente no(s) plano(s): {', '.join(map(str, missing_anchor_shots))}."})

    fail_count = sum(1 for f in findings if f["severity"] == "FAIL")
    warn_count = sum(1 for f in findings if f["severity"] == "WARN")
    status = "FAIL" if fail_count > 0 else "PASS"

    return {
        "status": status, "source": source, "engine": engine_key, "mode": mode_key, "shots": len(shots),
        "words": wc, "chars": cc, "budget": {"min_words": min_w, "max_words": max_w, "max_chars": max_chars},
        "speech_words": speech_words_total, "speech_duration_est_s": max_shot_speech_s,
        "duration_target_s": duration, "anchor_checked": bool(anchor),
        "missing_anchor_shots": missing_anchor_shots, "fail_count": fail_count,
        "warn_count": warn_count, "findings": findings,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Validador deterministico de prompts de video escalado por duracao e modo.")
    parser.add_argument("input", nargs="?", default="-", help="Arquivo de prompt ou '-' para stdin.")
    parser.add_argument("--engine", choices=sorted({k for k in ENGINE_DURATION_LIMITS if k != "default"} | set(ENGINE_ALIASES)), default=None, help="Motor alvo.")
    parser.add_argument("--mode", choices=["t2v", "i2v", "flf2v", "v2v", "extend"], default="t2v", help="Modo de geracao (padrao: t2v).")
    parser.add_argument("--duration", type=float, default=8.0, help="Duracao alvo do plano em segundos (padrao: 8.0).")
    parser.add_argument("--anchor", default=None, help="Frase-ancora obrigatoria presente em todos os planos.")
    parser.add_argument("--json", action="store_true", help="Emite saida em JSON estruturado.")
    args = parser.parse_args()

    if args.duration <= 0:
        return emit_error("--duration deve ser > 0.", args.input, args.json)

    try:
        raw_text = read_input(args.input)
    except OSError as exc:
        return emit_error(f"nao foi possivel ler '{args.input}': {exc}", args.input, args.json)

    payload = lint_text(raw_text, engine=args.engine, duration=args.duration, mode=args.mode, anchor=args.anchor, source=args.input)
    if args.json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    elif payload.get("error"):
        print(f"FAIL: {payload['error']}")
    else:
        b = payload["budget"]
        print(f"video_prompt_lint: {payload['status']} | engine={payload['engine']} | modo={payload['mode']} | duracao={payload['duration_target_s']:g}s | orcamento={b['min_words']}-{b['max_words']}p | planos={payload['shots']} | palavras={payload['words']} | fala_max_plano={payload['speech_duration_est_s']}s/{payload['duration_target_s']:g}s | fails={payload['fail_count']} | warns={payload['warn_count']}")
        for f in payload["findings"]:
            sample = f" | ex: {', '.join(f['samples'])}" if f.get("samples") else ""
            print(f"  [{f['severity']}] {f['code']}: {f['message']}{sample}")
        if not payload["findings"]:
            print("  Prompt de video aprovado.")
    return 1 if payload["status"] == "FAIL" else 0


if __name__ == "__main__":
    raise SystemExit(main())
