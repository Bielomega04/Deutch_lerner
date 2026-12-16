import json
import random

json_path = "./deuth_lerner.json"

GREEN = "\033[92m"
RED = "\033[91m"
RESET = "\033[0m"


def load_vocabulary(path):
    with open(path, "r", encoding="utf-8") as file:
        return json.load(file)


def select_topics(data):
    topics = list(data)

    print("=======SELECT THE TOPIC TO STUDY=======")
    for i, topic in enumerate(topics, start=0):
        print(f"{i}. {topic.capitalize()}")

    raw_input = input(
        "\nSelect the identifiers of the topics you want to study (ex: 1,3,5): "
    )
    clean_input = raw_input.replace(",", " ")

    selected_id = []
    for w in clean_input.split():
        if not w.isdigit():
            print("Select the topics by its number please")
            return False
        topic_id = int(w)
        # Corregido: >= en lugar de > para evitar IndexError si pones el último número + 1
        if topic_id < 0 or topic_id >= len(topics):
            print("Introduce the correct topic id please")
            return False

        selected_id.append(topic_id)

    # erases repeated identifiers
    selected_id = list(dict.fromkeys(selected_id))

    session_word_list = []
    if selected_id:
        selected_topics = []

        for idx in selected_id:
            topic_name = topics[idx]
            selected_topics.append(topic_name)
            # AQUÍ ESTÁ LA SOLUCIÓN: extraemos clave (ca) y valor (de) con .items()
            for ca_word, de_word in data[topic_name].items():
                session_word_list.append({"ca": ca_word, "de": de_word})

        print(f"\nSelected topics: {', '.join(selected_topics)}")
        print(f"Total amount of loaded words: {len(session_word_list)}\n")
    else:
        print("Please, select any topic to start")
        return False

    return session_word_list


def manage_session(session_word_list):
    round_word_list = session_word_list.copy()
    random.shuffle(round_word_list)

    right_words = 0
    missed_words = []

    print("=======Starting the study session======")

    for i, item in enumerate(round_word_list, start=1):
        original_word = item["ca"]
        traduction = item["de"]

        print(f"[{i} / {len(round_word_list)}] Traduce: {original_word}")
        user_request = input("Answer: ").strip()

        if user_request == traduction:
            print(f"{GREEN}Correct!{RESET}\n")
            right_words += 1
        else:
            print(f"{RED}Incorrect. The correct answer is: {traduction}{RESET}\n")
            # Añadimos la palabra fallada para la ronda de repaso
            missed_words.append(item)

    # Guardamos el número de fallos iniciales antes de vaciar missed_words en el repaso
    initial_misses = len(missed_words)

    if missed_words:
        print("=======Review round======")
        print(f"You have {len(missed_words)} words to review\n")

        random.shuffle(missed_words)
        while missed_words:
            actual_item = missed_words[0]
            original_word = actual_item["ca"]
            traduction = actual_item["de"]

            print(f"Review: {original_word}")
            user_request = input("Answer: ").strip()

            if user_request == traduction:
                print(f"{GREEN}Correct! Word reviewed.{RESET}\n")
                # pop(0) elimina el primer elemento (el que acabas de acertar)
                missed_words.pop(0)
            else:
                print(f"{RED}Incorrect. The correct answer was {traduction}.{RESET}\n")
                missed_words.append(missed_words.pop(0))

    total = len(session_word_list)

    print("\n========================================")
    print("            FINAL REVIEW                 ")
    print("========================================")
    print(f"Total de palabras estudiadas : {total}")
    print(f"Aciertos a la primera        : {GREEN}{right_words}{RESET}")
    print(f"Fallos iniciales             : {RED}{initial_misses}{RESET}")
    print(f"Porcentaje de precisión      : {(right_words / total) * 100:.1f}%\n")


def main():
    print("Welcome to the ultimate studying tool")

    data = load_vocabulary(json_path)
    session_word_list = select_topics(data)

    # Solo iniciamos la sesión si se seleccionaron temas válidos
    if session_word_list:
        manage_session(session_word_list)


if __name__ == "__main__":
    main()
