"""Seçmeli: parantez eşleştirme ve son ekli ifade hesabı."""


def balanced(text):
    partner = {")": "(", "]": "["}
    stack = []
    for symbol in text:
        if symbol in "([":
            stack.append(symbol)
        elif symbol in partner:
            if not stack or stack.pop() != partner[symbol]:
                return False
    return not stack


def evaluate(tokens):
    stack = []
    for token in tokens:
        if token in ("+", "-", "*"):
            if len(stack) < 2:
                raise ValueError("eksik işlenen")
            right = stack.pop()
            left = stack.pop()
            stack.append(left + right if token == "+"
                         else left - right if token == "-" else left * right)
        else:
            stack.append(int(token))
    if len(stack) != 1:
        raise ValueError("eksik işlem")
    return stack[0]


if __name__ == "__main__":
    for text in ("[(12)]", "[(12])", "((41)"):
        print(text, balanced(text))
    print(evaluate("8 3 2 * -".split()))
