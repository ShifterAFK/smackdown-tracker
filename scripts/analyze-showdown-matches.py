#!/usr/bin/env python3
"""Read-only exploratory analysis of approved Showdown Smackdown matches.

Input JSON contract:
{
  "matches": [{"id", "event_id", "theme_id", "winner", "status",
                "blue_draft_known", "red_draft_known", "played_at", "created_at"}],
  "picks":   [{"match_id", "side", "pick_order", "hero_id"}],
  "heroes":  [{"id", "name", "class", "faction"}],
  "themes":  [{"event_id", "id", "name"}]
}

The input is an export of already-recorded database rows. This script never
connects to or writes to Supabase. It deliberately excludes unapproved,
unknown-order, incomplete, duplicate-hero and malformed matches.

The adjusted model is descriptive, not a pre-match predictor: ridge-logistic
coefficients estimate associations after controlling for the other included
features. Ally-pair terms are symmetric because match outcomes alone cannot
identify which member of a duo benefits more. Map terms are map-period
associations, not causal map effects, because map rotations also track time.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path


def sigmoid(value: float) -> float:
    if value >= 0:
        z = math.exp(-min(value, 700.0))
        return 1.0 / (1.0 + z)
    z = math.exp(max(value, -700.0))
    return z / (1.0 + z)


def wilson_interval(wins: int, total: int, z: float = 1.96) -> list[float] | None:
    if not total:
        return None
    p = wins / total
    den = 1.0 + z * z / total
    center = (p + z * z / (2 * total)) / den
    margin = z * math.sqrt((p * (1 - p) + z * z / (4 * total)) / total) / den
    return [max(0.0, center - margin), min(1.0, center + margin)]


def tier(n: int, minimum: int) -> str:
    if n < minimum:
        return "za_mało_danych"
    if n < 20:
        return "słaby_sygnal"
    if n < 50:
        return "umiarkowane_wsparcie"
    return "duża_próbka_opisowa"


def load_dataset(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)
    for key in ("matches", "picks", "heroes", "themes"):
        if not isinstance(data.get(key), list):
            raise ValueError(f"Input must contain a list named '{key}'.")
    return data


def validate_matches(data: dict) -> tuple[list[dict], dict]:
    heroes = {str(h["id"]): h for h in data["heroes"] if h.get("id") is not None}
    themes = {(str(t.get("event_id", "")), str(t["id"])): t
              for t in data["themes"] if t.get("id") is not None}
    picks_by_match: dict[str, list[dict]] = defaultdict(list)
    for pick in data["picks"]:
        if pick.get("match_id") is not None:
            picks_by_match[str(pick["match_id"])].append(pick)

    counts = Counter()
    accepted = []
    for match in data["matches"]:
        match_id = str(match.get("id", ""))
        if match.get("status") != "approved":
            counts["not_approved"] += 1
            continue
        if match.get("blue_draft_known") is not True or match.get("red_draft_known") is not True:
            counts["unknown_draft_order"] += 1
            continue
        picks = picks_by_match.get(match_id, [])
        valid = len(picks) == 6
        valid = valid and all(p.get("side") in ("BLUE", "RED") for p in picks)
        valid = valid and all(p.get("pick_order") in (1, 2, 3) for p in picks)
        slots = {(p.get("side"), p.get("pick_order")) for p in picks}
        valid = valid and len(slots) == 6
        hero_ids = [str(p.get("hero_id", "")) for p in picks]
        valid = valid and len(set(hero_ids)) == 6 and all(h in heroes for h in hero_ids)
        valid = valid and match.get("winner") in ("BLUE", "RED")
        valid = valid and bool(match.get("theme_id"))
        if not valid:
            counts["incomplete_or_invalid"] += 1
            continue
        by_side = {side: sorted((p for p in picks if p["side"] == side),
                                key=lambda p: p["pick_order"])
                   for side in ("BLUE", "RED")}
        if any(len(by_side[s]) != 3 for s in by_side):
            counts["incomplete_or_invalid"] += 1
            continue
        event_id = str(match.get("event_id", ""))
        theme_id = str(match["theme_id"])
        theme = themes.get((event_id, theme_id), {})
        accepted.append({
            **match,
            "id": match_id,
            "event_id": event_id,
            "theme_id": theme_id,
            "theme_name": theme.get("name") or theme_id,
            "blue": [str(p["hero_id"]) for p in by_side["BLUE"]],
            "red": [str(p["hero_id"]) for p in by_side["RED"]],
            "blue_win": int(match["winner"] == "BLUE"),
        })
        counts["included"] += 1

    if not accepted:
        raise ValueError("No approved, complete, known-order matches passed validation.")
    return accepted, {"input_matches": len(data["matches"]),
                      "input_picks": len(data["picks"]),
                      "excluded_or_included": dict(counts)}


def fit_ridge_logistic(rows: list[dict], min_pair_support: int,
                       ridge: float = 8.0, max_iter: int = 4000) -> dict:
    """Fit sparse signed features with accelerated gradient descent; stdlib only."""
    support = Counter()
    for row in rows:
        for side in ("blue", "red"):
            for hero in row[side]:
                support[("hero", hero)] += 1
            for order, hero in enumerate(row[side], 1):
                global_slot = ({"blue": {1: 1, 2: 4, 3: 5},
                                "red": {1: 2, 2: 3, 3: 6}}[side][order])
                support[("hero_slot", hero, str(global_slot))] += 1
            for a, b in combinations(sorted(row[side]), 2):
                support[("ally", a, b)] += 1
        for a in row["blue"]:
            for b in row["red"]:
                key = tuple(sorted((a, b)))
                support[("opponent", *key)] += 1
        for hero in row["blue"] + row["red"]:
            support[("maphero", row["theme_id"], hero)] += 1

    feature_meta = [("intercept", "all", None)]
    maps = sorted({r["theme_id"] for r in rows})
    for map_id in maps[1:]:
        feature_meta.append(("map", map_id, None))
    for key, n in sorted(support.items()):
        if key[0] == "hero" and n >= 2:
            feature_meta.append(("hero", key[1], n))
    for key, n in sorted(support.items(), key=lambda item: item[0]):
        if key[0] == "ally" and n >= min_pair_support:
            feature_meta.append(("ally", key[1:], n))
        elif key[0] == "opponent" and n >= min_pair_support:
            feature_meta.append(("opponent", key[1:], n))
        elif key[0] == "hero_slot" and n >= min_pair_support:
            feature_meta.append(("hero_slot", key[1:], n))
        elif key[0] == "maphero" and n >= min_pair_support:
            feature_meta.append(("maphero", key[1:], n))

    index = {(kind, value): i for i, (kind, value, _) in enumerate(feature_meta)}
    vectors = []
    y = []
    for row in rows:
        x = {0: 1.0}
        map_idx = index.get(("map", row["theme_id"]))
        if map_idx is not None:
            x[map_idx] = 1.0
        for hero in row["blue"]:
            idx = index.get(("hero", hero))
            if idx is not None:
                x[idx] = x.get(idx, 0.0) + 1.0
        for hero in row["red"]:
            idx = index.get(("hero", hero))
            if idx is not None:
                x[idx] = x.get(idx, 0.0) - 1.0
        for side, sign, slot_map in (("blue", 1.0, {1: 1, 2: 4, 3: 5}),
                                    ("red", -1.0, {1: 2, 2: 3, 3: 6})):
            for order, hero in enumerate(row[side], 1):
                idx = index.get(("hero_slot", (hero, str(slot_map[order]))))
                if idx is not None:
                    x[idx] = x.get(idx, 0.0) + sign
        for side, sign in (("blue", 1.0), ("red", -1.0)):
            for a, b in combinations(sorted(row[side]), 2):
                idx = index.get(("ally", (a, b)))
                if idx is not None:
                    x[idx] = x.get(idx, 0.0) + sign
        for a in row["blue"]:
            for b in row["red"]:
                pair = tuple(sorted((a, b)))
                idx = index.get(("opponent", pair))
                if idx is not None:
                    # Positive coefficient favors the lexically first hero when it is BLUE.
                    sign = 1.0 if a == pair[0] else -1.0
                    x[idx] = x.get(idx, 0.0) + sign
        for hero in row["blue"]:
            idx = index.get(("maphero", (row["theme_id"], hero)))
            if idx is not None:
                x[idx] = x.get(idx, 0.0) + 1.0
        for hero in row["red"]:
            idx = index.get(("maphero", (row["theme_id"], hero)))
            if idx is not None:
                x[idx] = x.get(idx, 0.0) - 1.0
        vectors.append(x)
        y.append(float(row["blue_win"]))

    n, p = len(vectors), len(feature_meta)
    beta = [0.0] * p
    beta[0] = math.log((sum(y) + 0.5) / (n - sum(y) + 0.5))
    extrapolated = beta[:]
    momentum = 1.0
    step = 0.08
    converged = False
    for iteration in range(1, max_iter + 1):
        grad = [0.0] * p
        for x, target in zip(vectors, y):
            z = sum(extrapolated[j] * value for j, value in x.items())
            residual = sigmoid(z) - target
            for j, value in x.items():
                grad[j] += residual * value / n
        for j in range(1, p):
            grad[j] += ridge * extrapolated[j] / n
        max_grad = max(abs(g) for g in grad)
        if iteration % 10 == 0 and max_grad < 2e-6:
            converged = True
            break
        updated = [extrapolated[j] - step * grad[j] for j in range(p)]
        next_momentum = (1.0 + math.sqrt(1.0 + 4.0 * momentum * momentum)) / 2.0
        factor = (momentum - 1.0) / next_momentum
        extrapolated = [updated[j] + factor * (updated[j] - beta[j]) for j in range(p)]
        beta, momentum = updated, next_momentum

    def log_loss(coefficients: list[float]) -> float:
        total = 0.0
        for x, target in zip(vectors, y):
            prob = min(max(sigmoid(sum(coefficients[j] * value for j, value in x.items())), 1e-12), 1 - 1e-12)
            total -= target * math.log(prob) + (1 - target) * math.log(1 - prob)
        return total / n

    coefficients = []
    for i, (kind, value, count) in enumerate(feature_meta):
        if kind == "intercept":
            label = "intercept"
        elif kind == "map":
            label = str(value)
        elif kind == "hero":
            label = str(value)
        else:
            label = "|".join(value) if isinstance(value, tuple) else str(value)
        coefficients.append({"type": kind, "key": label, "support": count,
                             "log_odds_effect": round(beta[i], 6),
                             "odds_ratio": round(math.exp(max(-20, min(20, beta[i]))), 4)})
    return {"ridge_lambda": ridge, "iterations": iteration, "converged": converged,
            "max_gradient": round(max_grad, 9), "log_loss_in_sample": round(log_loss(beta), 6),
            "feature_count": p, "coefficients": coefficients}


def analyze(rows: list[dict], quality: dict, data: dict,
            min_pair_support: int) -> dict:
    heroes = {str(h["id"]): h for h in data["heroes"]}
    overall = Counter()
    by_side = defaultdict(Counter)
    by_map = defaultdict(Counter)
    ally = defaultdict(Counter)
    opponent = defaultdict(Counter)
    maphero = defaultdict(Counter)
    map_totals = defaultdict(Counter)

    for row in rows:
        blue_won = row["blue_win"]
        map_totals[row["theme_id"]]["matches"] += 1
        map_totals[row["theme_id"]]["blue_wins"] += blue_won
        for side, heroes_on_side, won in (("BLUE", row["blue"], blue_won),
                                           ("RED", row["red"], 1 - blue_won)):
            for slot, hero in enumerate(heroes_on_side, 1):
                overall[hero + "|appearances"] += 1
                overall[hero + "|wins"] += won
                by_side[(hero, side)]["appearances"] += 1
                by_side[(hero, side)]["wins"] += won
                by_map[(hero, row["theme_id"])]["appearances"] += 1
                by_map[(hero, row["theme_id"])]["wins"] += won
                maphero[(row["theme_id"], hero)]["appearances"] += 1
                maphero[(row["theme_id"], hero)]["wins"] += won
            for a, b in combinations(sorted(heroes_on_side), 2):
                key = (a, b)
                ally[key]["appearances"] += 1
                ally[key]["wins"] += won
        for a in row["blue"]:
            for b in row["red"]:
                key = tuple(sorted((a, b)))
                opponent[key]["appearances"] += 1
                # Win is credited to the alphabetically first hero when it is BLUE.
                first_is_blue = (a == key[0])
                opponent[key]["first_hero_wins"] += int((blue_won == 1) == first_is_blue)

    model = fit_ridge_logistic(rows, min_pair_support)
    coefs = {(c["type"], c["key"]): c for c in model["coefficients"]}

    hero_profiles = []
    for hero, meta in sorted(heroes.items(), key=lambda item: (item[1].get("name", ""), item[0])):
        n = overall[hero + "|appearances"]
        if not n:
            continue
        w = overall[hero + "|wins"]
        hero_profiles.append({
            "hero_id": hero, "name": meta.get("name", hero),
            "class": meta.get("class"), "faction": meta.get("faction"),
            "appearances": n, "wins": w, "losses": n - w,
            "win_rate": round(w / n, 4), "win_rate_95ci": wilson_interval(w, n),
            "adjusted_team_effect_log_odds": coefs.get(("hero", hero), {}).get("log_odds_effect"),
            "side_breakdown": {
                side: {"appearances": by_side[(hero, side)]["appearances"],
                       "wins": by_side[(hero, side)]["wins"],
                       "win_rate": round(by_side[(hero, side)]["wins"] / by_side[(hero, side)]["appearances"], 4)
                       if by_side[(hero, side)]["appearances"] else None}
                for side in ("BLUE", "RED")},
            "map_breakdown": [
                {"theme_id": map_id, "map_name": next((r["theme_name"] for r in rows if r["theme_id"] == map_id), map_id),
                 "appearances": by_map[(hero, map_id)]["appearances"],
                 "wins": by_map[(hero, map_id)]["wins"],
                 "win_rate": round(by_map[(hero, map_id)]["wins"] / by_map[(hero, map_id)]["appearances"], 4)}
                for map_id in sorted({r["theme_id"] for r in rows}) if by_map[(hero, map_id)]["appearances"]
            ]
        })

    ally_pairs = []
    for (a, b), stats in sorted(ally.items(), key=lambda item: (-item[1]["appearances"], item[0])):
        n, w = stats["appearances"], stats["wins"]
        coef = coefs.get(("ally", a + "|" + b))
        ally_pairs.append({"hero_a": a, "hero_a_name": heroes[a].get("name", a),
                           "hero_b": b, "hero_b_name": heroes[b].get("name", b),
                           "appearances": n, "team_wins": w, "team_win_rate": round(w / n, 4),
                           "adjusted_log_odds_effect": coef["log_odds_effect"] if coef else None,
                           "model_included": coef is not None,
                           "evidence": tier(n, min_pair_support)})

    opponent_pairs = []
    for (a, b), stats in sorted(opponent.items(), key=lambda item: (-item[1]["appearances"], item[0])):
        n, w = stats["appearances"], stats["first_hero_wins"]
        coef = coefs.get(("opponent", a + "|" + b))
        opponent_pairs.append({"hero_a": a, "hero_a_name": heroes[a].get("name", a),
                               "hero_b": b, "hero_b_name": heroes[b].get("name", b),
                               "appearances": n, "hero_a_side_wins": w,
                               "hero_a_side_win_rate": round(w / n, 4),
                               "adjusted_log_odds_effect": coef["log_odds_effect"] if coef else None,
                               "model_included": coef is not None,
                               "orientation": "wins credited to the side containing hero_a, regardless of Blue/Red assignment",
                               "evidence": tier(n, min_pair_support)})

    map_results = []
    for map_id in sorted(map_totals):
        stats = map_totals[map_id]
        n, w = stats["matches"], stats["blue_wins"]
        map_results.append({"theme_id": map_id,
                            "map_name": next((r["theme_name"] for r in rows if r["theme_id"] == map_id), map_id),
                            "matches": n, "blue_wins": w,
                            "blue_win_rate": round(w / n, 4),
                            "blue_win_rate_95ci": wilson_interval(w, n)})

    map_hero_effects = []
    for (map_id, hero), stats in sorted(maphero.items(), key=lambda item: (-item[1]["appearances"], item[0])):
        coef = coefs.get(("maphero", map_id + "|" + hero))
        n = stats["appearances"]
        if coef is not None or n >= min_pair_support:
            map_hero_effects.append({"theme_id": map_id, "hero_id": hero,
                                     "hero_name": heroes[hero].get("name", hero),
                                     "appearances": n, "wins": stats["wins"],
                                     "win_rate": round(stats["wins"] / n, 4),
                                     "adjusted_map_specific_effect_log_odds": coef["log_odds_effect"] if coef else None,
                                     "model_included": coef is not None,
                                     "evidence": tier(n, min_pair_support)})

    hero_slot_effects = []
    for coefficient in model["coefficients"]:
        if coefficient["type"] != "hero_slot":
            continue
        hero_id, global_slot = coefficient["key"].split("|")
        hero_slot_effects.append({"hero_id": hero_id,
                                  "hero_name": heroes.get(hero_id, {}).get("name", hero_id),
                                  "global_draft_slot": int(global_slot),
                                  "appearances": coefficient["support"],
                                  "adjusted_log_odds_effect": coefficient["log_odds_effect"]})

    return {
        "analysis_version": "showdown-match-relations-v1",
        "data_quality": {**quality, "analyzed_matches": len(rows),
                         "maps": len(map_totals), "heroes_seen": len(overall) // 2,
                         "minimum_pair_support_for_adjusted_terms": min_pair_support},
        "interpretation_limits": [
            "Wyniki opisują zależności w zapisanych meczach; nie dowodzą przyczynowości.",
            "Brak ustawienia oznacza, że nie da się przypisać efektu pola, pozycji, targetu ani aktywacji umiejętności.",
            "Efekt ally-pair jest symetryczny: same wyniki meczów nie identyfikują, który z dwóch bohaterów korzysta bardziej.",
            "Efekt przeciwnika opisuje kierunkową przewagę zestawienia po stronach Blue/Red, nie dowodzi mechanicznego countera.",
            "Efekty mapy są mapowo-okresowymi zależnościami; mapa zmieniała się w czasie, więc nie są czystym efektem przyczynowym mapy.",
            "Model jest dopasowany opisowo do całego przekazanego zbioru; log_loss_in_sample nie jest walidacją predykcyjną.",
            "Klasa i frakcja są metadanymi opisowymi; nie są traktowane jako dowód synergii.",
        ],
        "map_summary": map_results,
        "hero_profiles": hero_profiles,
        "ally_pairs": ally_pairs,
        "opponent_matchups": opponent_pairs,
        "map_hero_effects": map_hero_effects,
        "hero_slot_effects": hero_slot_effects,
        "adjusted_model": model,
    }


EXPORT_SQL = r"""WITH match_rows AS (
  SELECT id, event_id, theme_id, winner, status,
         blue_draft_known, red_draft_known, played_at, created_at
  FROM public.ss_matches
  WHERE status = 'approved'
), pick_rows AS (
  SELECT p.match_id, p.side, p.pick_order, p.hero_id
  FROM public.ss_match_heroes p
  JOIN match_rows m ON m.id = p.match_id
), hero_rows AS (
  SELECT h.id, h.name, h.class, h.faction
  FROM public.ss_heroes h
  WHERE EXISTS (SELECT 1 FROM pick_rows p WHERE p.hero_id = h.id)
), theme_rows AS (
  SELECT t.event_id, t.id, t.name
  FROM public.ss_themes t
  WHERE EXISTS (SELECT 1 FROM match_rows m
                WHERE m.event_id = t.event_id AND m.theme_id = t.id)
)
SELECT jsonb_build_object(
  'matches', COALESCE((SELECT jsonb_agg(to_jsonb(m) ORDER BY m.played_at, m.created_at, m.id)
                       FROM match_rows m), '[]'::jsonb),
  'picks', COALESCE((SELECT jsonb_agg(to_jsonb(p) ORDER BY p.match_id, p.side, p.pick_order)
                     FROM pick_rows p), '[]'::jsonb),
  'heroes', COALESCE((SELECT jsonb_agg(to_jsonb(h) ORDER BY h.name, h.id)
                      FROM hero_rows h), '[]'::jsonb),
  'themes', COALESCE((SELECT jsonb_agg(to_jsonb(t) ORDER BY t.event_id, t.id)
                      FROM theme_rows t), '[]'::jsonb)
) AS showdown_analysis_input;"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze recorded Showdown Smackdown match relationships.")
    parser.add_argument("input", nargs="?", type=Path, help="JSON export with matches, picks, heroes and themes arrays")
    parser.add_argument("--output", type=Path, help="Write report JSON here; default: stdout")
    parser.add_argument("--print-export-sql", action="store_true", help="Print the read-only Supabase export query and exit")
    parser.add_argument("--min-pair-support", type=int, default=8,
                        help="Minimum appearances before ally/opponent/map-hero terms enter adjusted model (default: 8)")
    args = parser.parse_args()
    if args.print_export_sql:
        print(EXPORT_SQL)
        return 0
    if not args.input:
        parser.error("input JSON is required unless --print-export-sql is used")
    if args.min_pair_support < 2:
        parser.error("--min-pair-support must be at least 2")
    try:
        data = load_dataset(args.input)
        rows, quality = validate_matches(data)
        report = analyze(rows, quality, data, args.min_pair_support)
        rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
        if args.output:
            args.output.write_text(rendered, encoding="utf-8")
        else:
            sys.stdout.write(rendered)
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
