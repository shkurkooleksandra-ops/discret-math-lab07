TRANSITIONS = {
    "q0": {"0": "qR", "1": "q1"},
    "q1": {"0": "qR", "1": "q2"},
    "q2": {"0": "qR", "1": "qR"},
    "qR": {"0": "qR", "1": "qR"},
}


def show_automaton():
    print("q0 — перевірка відомостей; q1 — перевірка марок.")
    print("q2 — приймальний стан; qR — повернення листа або помилка.")
    print("\nТаблиця переходів:\nСтан | 0  | 1")
    for state, row in TRANSITIONS.items():
        print(f"{state:4} | {row['0']:2} | {row['1']}")

def run_automaton(chain):
    state = "q0"
    print("Початковий стан: q0")
    for step, symbol in enumerate(chain, start=1):
        if symbol not in "01":
            print(f"Зупинка: недозволений символ {symbol!r}. Ланцюжок відхилено.")
            return False
        next_state = TRANSITIONS[state][symbol]
        remaining = chain[step:] or "(порожньо)"
        print(f"Крок {step}: {state} --{symbol}--> {next_state}; залишок: {remaining}")
        if state == "q0" and symbol == "0":
            print("Немає відомостей про отримувача — лист повернено.")
        elif state == "q1" and symbol == "0":
            print("Немає марок — лист повернено.")
        elif state == "q2":
            print("Зайві символи: потрібно рівно два.")
        state = next_state
    print(f"Зупинка. Кінцевий стан: {state}.")
    if state == "q2":
        print("Ланцюжок прийнято. Лист відправлено.")
    elif state == "qR":
        print("Ланцюжок відхилено.")
    else:
        print("Ланцюжок відхилено: недостатньо даних.")
    return state == "q2"


def main():
    print("Завдання 2б. Варіант 26: відправлення листа")
    print("Перший символ — відомості про отримувача, другий — марки.")
    print("1 — є, 0 — немає. Введіть два символи, наприклад 11 або 10.")
    show_automaton()
    chain = "".join(input("Введіть ланцюжок: ").split())
    run_automaton(chain)


if __name__ == "__main__":
    main()
