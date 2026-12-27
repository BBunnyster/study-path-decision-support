"""Учебное прозрачное ранжирование, не решение о приёме."""
import argparse
import json
import math
import sys

CRITERIA = ("математика", "программирование", "работа с людьми", "творчество")


def rank(programs, weights):
    if len(weights) != len(CRITERIA) or any(type(w) is not int or w < 0 for w in weights) or not sum(weights):
        raise ValueError("Нужны четыре целых неотрицательных веса, хотя бы один больше нуля")
    if not isinstance(programs, list) or not programs:
        raise ValueError("Каталог программ должен быть непустым списком")
    results = []
    for item in programs:
        if not isinstance(item, dict):
            raise ValueError("Каждая программа должна быть объектом")
        name, scores = item.get("name"), item.get("scores")
        if not isinstance(name, str) or not name.strip() or not isinstance(scores, list) or len(scores) != len(weights):
            raise ValueError("У программы нужны название и четыре оценки")
        if any(type(x) not in (int, float) or not math.isfinite(x) or not 0 <= x <= 5 for x in scores):
            raise ValueError("Оценки должны быть числами от 0 до 5")
        score = sum(w * s for w, s in zip(weights, scores)) / sum(weights)
        results.append((name, score))
    return sorted(results, key=lambda x: (-x[1], x[0].casefold()))


def main(argv=None):
    parser = argparse.ArgumentParser(description="Учебное сравнение направлений по предпочтениям")
    parser.add_argument("--data", required=True, help="JSON-каталог направлений")
    parser.add_argument("--weights", required=True, help="четыре целых веса через запятую")
    args = parser.parse_args(argv)
    try:
        weights = [int(x.strip()) for x in args.weights.split(",")]
        with open(args.data, encoding="utf-8") as f:
            programs = json.load(f)
        result = rank(programs, weights)
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"Ошибка: {exc}", file=sys.stderr)
        return 2
    print("Критерии:", ", ".join(CRITERIA))
    print("Учебное сравнение; данные примера не являются данными вуза.")
    for n, (name, score) in enumerate(result, 1):
        print(f"{n}. {name}: {score:.2f} из 5")
    return 0


if __name__ == "__main__":
    sys.exit(main())
