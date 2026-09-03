
import math
from functools import lru_cache
import matplotlib.pyplot as plt
import numpy as np

# ========== data/input handling ==========

def load_words(filename):
    with open(filename, 'r') as f:
        return [line.strip().upper() for line in f]

def input_str_to_list(prompt):
    return list(input(prompt).strip().upper())

def list_to_string(l):
    return ''.join(l)

# ========== guess evaluation ==========

@lru_cache(maxsize=None)
def evaluate(guess, possible_answer):
    result = ['0'] * 5
    used_answer = [False] * 5

    for i in range(5):
        if guess[i] == possible_answer[i]:
            result[i] = "G"
            used_answer[i] = True

    for i in range(5):
        if result[i] == '0':
            for j in range(5):
                if not used_answer[j] and guess[i] == possible_answer[j]:
                    result[i] = "Y"
                    used_answer[j] = True
                    break
    return result

def evaluate_all(guess, possible_answers, greens_and_yellows):
    new_possible_answers = []
    for word in possible_answers:
        if evaluate(guess, word) == greens_and_yellows:
            new_possible_answers.append(word)
    return new_possible_answers

def guess_groups(guess, possible_answers):
    pattern_counts = {}
    for answer in possible_answers:
        result = evaluate(guess, answer)
        key = list_to_string(result)
        if key not in pattern_counts:
            pattern_counts[key] = 0
        pattern_counts[key] += 1
    return pattern_counts

# ========== solving algorithms ==========

def minimax(possible_guesses, possible_answers):
    best_guess = None
    best_score = float('inf')
    for guess in possible_guesses:
        max_group = max(guess_groups(guess, possible_answers).values())
        if max_group < best_score:
            best_guess = guess
            best_score = max_group

    return best_guess, best_score

def entropy(possible_guesses, possible_answers):
    N = len(possible_answers)
    best_guess = None
    best_entropy = float('-inf')

    for guess in possible_guesses:
        groups = guess_groups(guess, possible_answers)
        e = 0
        for size in groups.values():
            p = size / N
            e -= p * math.log2(p)

        if e > best_entropy:
            best_entropy = e
            best_guess = guess

    return best_guess, best_entropy

# ========== next guess computation ==========

def next_guess(all_possibilities, new_possible_answers, algorithm, maximizing=0):
    n = len(new_possible_answers)

    if n == 1:
        return new_possible_answers[0]
    elif n <= 5:
        in_guess, in_score = algorithm(new_possible_answers, new_possible_answers)
        all_guess, all_score = algorithm(all_possibilities, new_possible_answers)
        if maximizing:
            return all_guess if all_score > in_score else in_guess
        else:
            return all_guess if all_score < in_score else in_guess
    else:
        return algorithm(all_possibilities, new_possible_answers)[0]


# ========== main functions ==========
    # best starters:    minimax: AESIR, entropy: SOARE

def rate_words():
    #next_guess(all_possibilities, possible_answers, entropy, 1)
    pass

def solo_play(first_guess):
    possible_answers = load_words('words.txt')
    all_possibilities = load_words("guesses.txt")
    guess = first_guess

    while 1:
        print("Current guess: ", guess)
        greens_and_yellows = input_str_to_list("type the colors of your guess in the following format: y0g00, where y = yellow, g = green and 0 = grey: ")

        new_possible_answers = evaluate_all(guess, possible_answers, greens_and_yellows)
        print("Remaining possibilities: ", new_possible_answers)
        print("Number of remaining possibilities: ", len(new_possible_answers))

        print("Computing the next guess...")
        guess = next_guess(all_possibilities, new_possible_answers, entropy, 1)
        possible_answers = new_possible_answers
        print("---------------------------------------------------------------------")
        if greens_and_yellows == list("GGGGG"):
            break

def alg_battle():

    all_possibilities = load_words("guesses.txt")
    possible_answers = load_words('words.txt')

    minimax_results = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0, "X": 0}
    entropy_results = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0, "X": 0}

    for answer in possible_answers:
        print(answer)
        entropy_possible_answers = possible_answers.copy()
        minimax_possible_answers = possible_answers.copy()

        minimax_guess = "AESIR"
        entropy_guess = "SOARE"

        i = 0
        while i < 5:
            minimax_state = evaluate(minimax_guess, answer)
            minimax_answers = evaluate_all(minimax_guess, minimax_possible_answers, minimax_state)
            minimax_guess = next_guess(all_possibilities, minimax_answers, minimax)
            minimax_possible_answers = minimax_answers
            i += 1
            if minimax_state == list("GGGGG"):
                minimax_results[i] += 1
                break
        else:
            minimax_results['X'] += 1

        j = 0
        while j < 5:
            entropy_state = evaluate(entropy_guess, answer)
            entropy_answers = evaluate_all(entropy_guess, entropy_possible_answers, entropy_state)
            entropy_guess = next_guess(all_possibilities, entropy_answers, entropy, 1)
            entropy_possible_answers = entropy_answers
            j += 1
            if entropy_state == list("GGGGG"):
                entropy_results[j] += 1
                break
        else: entropy_results['X'] += 1

    print(minimax_results)
    print(entropy_results)


def plot():
    x = np.arange(6)
    labels = ["1", "2", "3", "4", "5", "X"]

    minimax_dist = np.array([0, 48, 891, 1274, 118, 0])
    entropy_dist = np.array([0, 45, 1191, 1027, 67, 1])

    width = 0.4

    fig, ax = plt.subplots()

    ax.bar(x - width/2, minimax_dist, width, label="minimax")
    ax.bar(x + width/2, entropy_dist, width, label="entropy")

    ax.set_xticks(x)
    ax.set_xticklabels(labels)

    ax.set_title("Wordle solver average performances")
    ax.legend(loc="upper right")

    plt.show()


if __name__ == '__main__':
    solo_play(first_guess="SOARE")
    #alg_battle()
    #plot()
