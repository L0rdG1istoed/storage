import argparse
import os
import sys


def main():
    parser = argparse.ArgumentParser(
        description="Утилита для записи, чтения и анализа текстовых файлов."
    )

    # позиционный аргумент
    parser.add_argument(
        "text",
        nargs="?",
        help="Текст для записи в файл (обязателен, если не используются флаги -r или -c)"
    )

    # опциональный аргумент для имени файла
    parser.add_argument(
        "-f", "--file",
        default="Task1_output.txt",
        help="Имя файла для работы (по умолчанию: Task1_output.txt)"
    )

    # флаг для чтения файла без изменения
    parser.add_argument(
        "-r", "--read",
        action="store_true",
        help="Вывести содержимое указанного файла, не изменяя его"
    )

    # флаг для подсчёта строк и слов
    parser.add_argument(
        "-c", "--count",
        action="store_true",
        help="Подсчитать количество строк и слов в указанном файле"
    )

    args = parser.parse_args()

    # чтение файла
    if args.read:
        if not os.path.exists(args.file):
            print(f"Ошибка: файл '{args.file}' не найден.", file=sys.stderr)
            sys.exit(1)
        with open(args.file, "r", encoding="utf-8") as f:
            print(f.read())
        return

    # аналитика по файлу (строки и слова)
    if args.count:
        if not os.path.exists(args.file):
            print(f"Ошибка: файл '{args.file}' не найден.", file=sys.stderr)
            sys.exit(1)
        with open(args.file, "r", encoding="utf-8") as f:
            content = f.read()
            lines_count = len(content.splitlines())
            words_count = len(content.split())
        print(f"Файл: {args.file}")
        print(f"Количество строк: {lines_count}")
        print(f"Количество слов: {words_count}")
        return

    # валидация данных (если текст для записи не передан)
    if args.text is None or args.text.strip() == "":
        parser.error("не передан текст для записи! Укажите текст или используйте флаги -r / -c.")

    # запись текста в файл
    with open(args.file, "w", encoding="utf-8") as f:
        f.write(args.text + "\n")
    print(f"Текст записан в файл '{args.file}'.")


if __name__ == "__main__":
    main()
