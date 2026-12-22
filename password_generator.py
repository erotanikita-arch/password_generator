import secrets
import string


def generate_password(length: int = 16,
                      use_upper: bool = True,
                      use_symbols: bool = True) -> str:
    """Генерирует пароль из латинских букв и цифр.
    Цифры присутствуют всегда."""
    if length < 4:
        raise ValueError("Длина пароля должна быть не меньше 4 символов.")

    lowercase = string.ascii_lowercase
    uppercase = string.ascii_uppercase
    digits = string.digits
    symbols = "!@#$%^&*()-_=+[]{};:,.<>?"

    alphabet = lowercase + digits
    required = [secrets.choice(lowercase), secrets.choice(digits)]

    if use_upper:
        alphabet += uppercase
        required.append(secrets.choice(uppercase))
    if use_symbols:
        alphabet += symbols
        required.append(secrets.choice(symbols))

    password_chars = required + [secrets.choice(alphabet)
                                 for _ in range(length - len(required))]
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


if __name__ == "__main__":
    try:
        length = int(input("Длина пароля (по умолчанию 16): ") or 16)
    except ValueError:
        print("Нужно ввести число.")
        raise SystemExit(1)

    try:
        print("Ваш пароль:", generate_password(length))
    except ValueError as e:
        print(f"Ошибка: {e}")
        raise SystemExit(1)