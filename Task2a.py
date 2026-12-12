import unicodedata


def normalize(text):
    text = unicodedata.normalize("NFKC", text)
    return "".join(text.split()).translate(str.maketrans("·∙×", "***"))


def build_tree(text):
    if not text:
        raise ValueError("Порожній вираз або пропущений операнд.")
    depth, plus, multiply = 0, -1, -1
    for i, symbol in enumerate(text):
        if symbol == "(":
            depth += 1
        elif symbol == ")":
            depth -= 1
        elif symbol not in "xy12+*":
            raise ValueError(f"Недозволений символ: {symbol}")
        elif depth == 0 and symbol == "+":
            plus = i
        elif depth == 0 and symbol == "*":
            multiply = i
        if depth < 0:
            raise ValueError("Зайва закривальна дужка.")
    if depth:
        raise ValueError("Не всі дужки закрито.")
    position = plus if plus >= 0 else multiply
    if position >= 0:
        return "<E>", [build_tree(text[:position]), (text[position], []), build_tree(text[position + 1:])]
    if text[0] == "(" and text[-1] == ")":
        return "<E>", [("(", []), build_tree(text[1:-1]), (")", [])]
    if text in ("x", "y", "1", "2"):
        return "<E>", [("<V>" if text in "xy" else "<C>", [(text, [])])]
    raise ValueError(f"Неправильний фрагмент: {text}")


def show_derivation(tree):
    chain, step = [tree], 0
    print("0. <E>")
    while True:
        for i, (symbol, children) in enumerate(chain):
            if children:
                chain[i:i + 1] = children
                step += 1
                rule = "".join(node[0] for node in children)
                print(f"{step}. {''.join(node[0] for node in chain)}    ({symbol} -> {rule})")
                break
        else:
            return "".join(node[0] for node in chain)


def check_expression(text):
    try:
        tree = build_tree(normalize(text))
        print("Ланцюжок можна вивести.")
        show_derivation(tree)
        return True
    except (ValueError, RecursionError) as error:
        print("Ланцюжок НЕ можна вивести:", error)
        return False


if __name__ == "__main__":
    print("Завдання 2а. Перевірка виразу за граматикою:")
    print("<E> ::= (<E>) | <E>+<E> | <E>*<E> | <V> | <C>")
    print("<V> ::= x | y; <C> ::= 1 | 2")
    check_expression(input("Введіть свій вираз: "))
