EMPTY_MARKERS = {"eps", "\u03b5", "\u03bb", "\u039b",
                 r"\u03b5", r"\u03bb", r"\u039b"}


def read_symbols(prompt):
    symbols = input(prompt).replace(",", " ").split()
    if any(len(s) != 1 or s in "\u03b5\u03f5\u03bb\u039b|\u2192->:=,{}" for s in symbols):
        raise ValueError("Вводьте односимвольні позначення без службових знаків.")
    return set(symbols)


def read_rules(count):
    rules = []
    for i in range(count):
        text = "".join(input(f"Правило {i + 1}: ").split())
        text = text.replace("::=", "->").replace("\u2192", "->").replace(r"\u2192", "->")
        if text.count("->") != 1:
            raise ValueError("Правило записують так: S -> 1A | eps")
        left, right = text.split("->")
        for part in right.split("|"):
            if not part:
                raise ValueError("Для порожнього ланцюжка введіть eps.")
            rules.append((left, "" if part in EMPTY_MARKERS else part))
    return rules


def rule_text(rule):
    left, right = rule
    return f"{left} -> {right or 'eps'}"


def classify_grammar(nonterminals, terminals, start, rules):
    if not nonterminals or len(start) != 1 or start not in nonterminals:
        raise ValueError("Початковий символ має бути одним із нетерміналів.")
    if nonterminals & terminals:
        raise ValueError("Термінали й нетермінали не повинні збігатися.")
    if not rules:
        raise ValueError("Потрібне хоча б одне правило.")
    for left, right in rules:
        if set(left + right) - (nonterminals | terminals):
            raise ValueError(f"У правилі {rule_text((left, right))} є неоголошений символ.")
        if not set(left) & nonterminals:
            raise ValueError("Зліва кожного правила має бути хоча б один нетермінал.")

    context_free = all(len(left) == 1 for left, right in rules)
    right_forms, left_forms = [], []
    for left, right in rules:
        only_terminals = set(right) <= terminals
        right_forms.append(only_terminals or bool(right) and right[-1] in nonterminals and set(right[:-1]) <= terminals)
        left_forms.append(only_terminals or bool(right) and right[0] in nonterminals and set(right[1:]) <= terminals)

    if context_free and (all(right_forms) or all(left_forms)):
        direction = "праволінійні" if all(right_forms) else "ліволінійні"
        return 3, f"Зліва один нетермінал. Усі правила {direction}; порожні й одиничні правила дозволено."
    if context_free:
        bad = next((i for i in range(len(rules)) if not right_forms[i] and not left_forms[i]), None)
        reason = f"Правило {rule_text(rules[bad])} не лінійне." if bad is not None else "Змішані право- та ліволінійні правила."
        return 2, "Зліва кожного правила один нетермінал. Не тип 3: " + reason

    start_on_right = any(start in right for left, right in rules)
    shortening = [(left, right) for left, right in rules if len(left) > len(right)
                  and not (left == start and not right and not start_on_right)]
    witness = next(rule for rule in rules if len(rule[0]) > 1)
    reason = f"Не типи 3 і 2: у правилі {rule_text(witness)} зліва кілька символів. "
    if not shortening:
        return 1, reason + "Правила не скорочують довжину; S -> eps дозволено лише без S у правих частинах."
    rule = shortening[0]
    return 0, reason + f"Не тип 1: {rule_text(rule)} - недозволене скорочення {len(rule[0])} -> {len(rule[1])}."


def main():
    print("Додаткове завдання. Визначення типу граматики")
    print("Кожний символ - один знак. Порожній ланцюжок позначайте eps.")
    try:
        nonterminals = read_symbols("Нетермінали через пробіл (наприклад, S A B): ")
        terminals = read_symbols("Термінали через пробіл (наприклад, 0 1): ")
        start = input("Початковий символ: ").strip()
        count = int(input("Кількість рядків правил: "))
        if count < 1:
            raise ValueError("Кількість рядків має бути додатною.")
        print("Приклад запису: S -> 1A | eps")
        rules = read_rules(count)
        grammar_type, reason = classify_grammar(nonterminals, terminals, start, rules)
        names = {3: "регулярна", 2: "контекстно-вільна", 1: "контекстно-залежна (нескорочувальна)", 0: "необмежена"}
        print("\nВведені продукції:")
        for rule in rules:
            print(rule_text(rule))
        print(f"\nТип {grammar_type} - {names[grammar_type]} граматика.")
        print("Пояснення:", reason)
    except ValueError as error:
        print("Помилка введення:", error)


if __name__ == "__main__":
    main()
