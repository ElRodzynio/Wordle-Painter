import sys


def get_feedback(guess, secret):
    result = ['.'] * 5
    secret_list = list(secret)
    guess_list = list(guess)

    for i in range(5):
        if guess_list[i] == secret_list[i]:
            result[i] = 'O'
            secret_list[i] = None
            guess_list[i] = None

    for i in range(5):
        if result[i] == '.' and guess_list[i] is not None:
            if guess_list[i] in secret_list:
                result[i] = 'X'
                secret_list[secret_list.index(guess_list[i])] = None

    return "".join(result)


def main():
    file_path = "slowa.txt"

    pattern_grid = [
        ". O O O .",
        "O O O X X",
        "O O O X X",
        "O O O O .",
        ". O O O .",
        ". O . O ."
    ]

    print("Target pattern:")
    for row in pattern_grid:
        print(row)
    print("-" * 50)

    clean_patterns = [p.replace(" ", "").upper() for p in pattern_grid]

    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            dictionary = [line.strip().upper() for line in f if len(line.strip()) == 5]
    except FileNotFoundError:
        print(f"Error: File {file_path} not found.")
        return

    found_count = 0

    for target_word in dictionary:
        attempts = []
        is_possible = True

        for pattern in clean_patterns:
            match_found = False
            for candidate in dictionary:
                if get_feedback(candidate, target_word) == pattern:
                    attempts.append(candidate)
                    match_found = True
                    break

            if not match_found:
                is_possible = False
                break

        if is_possible:
            found_count += 1
            attempts_str = ", ".join(attempts)
            print(f"{found_count}. {target_word} ({attempts_str})")

    print("-" * 50)
    print(f"Total found: {found_count}")


if __name__ == "__main__":
    main()