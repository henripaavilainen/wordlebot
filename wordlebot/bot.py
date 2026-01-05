
def load_words(filename):
    with open(filename, 'r') as f:
        return [line.strip().upper() for line in f]

def input_str_to_list(prompt):
    return list(input(prompt).strip().upper())

def evaluation(guess, possible_answer):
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
        if evaluation(guess, word) == greens_and_yellows:
            new_possible_answers.append(word)
    return new_possible_answers

def calculate_best_guess(all_possibilities, guess, greens_and_yellows, possible_answers):
    pass

def list_to_string(l):
    return ''.join(l)

def guess_score(guess, possible_answers):
    pattern_counts = {}

    for answer in possible_answers:
        result = evaluation(guess, answer)
        key = list_to_string(result)
        if key not in pattern_counts:
            pattern_counts[key] = 0
        pattern_counts[key] += 1

    return max(pattern_counts.values())

def guess_minimax(possible_guesses, possible_answers):
    best_guess = None
    best_score = float('inf')
    for guess in possible_guesses:
        score = guess_score(guess, possible_answers)
        if score < best_score:
            best_guess = guess
            best_score = score

    return best_guess, best_score

def next_guess(all_possibilities, new_possible_answers):
    n = len(new_possible_answers)

    if n == 1:
        return new_possible_answers[0]
    elif n < 5:
        in_guess, in_score = guess_minimax(new_possible_answers, new_possible_answers)
        all_guess, all_score = guess_minimax(all_possibilities, new_possible_answers)
        if all_score < in_score:
            return all_guess
        else:
            return in_guess
    else:
        return guess_minimax(all_possibilities, new_possible_answers)[0]

all_possibilities = load_words('words.txt')
all = load_words("guesses.txt")
prev_possibilities = all_possibilities
guess = "AESIR" #AESIR #next_guess(all, all_possibilities)

while 1:
    #guess = input("type the current guess in all CAPS: ")
    print("Next guess: ", guess)
    greens_and_yellows = input_str_to_list("type the colors of your guess in the following format: Y0G00, where y = yellow, g = green and 0 = grey: ")
    possible_answers = prev_possibilities

    new_possible_answers = evaluate_all(guess, possible_answers, greens_and_yellows)

    print("remaining possibilities: ", new_possible_answers)
    print("number of remaining possibilities: ", len(new_possible_answers))
    guess = next_guess(all, new_possible_answers)
    prev_possibilities = new_possible_answers
    print("---------------------------------------------------------------------")
    if greens_and_yellows == list("GGGGG"):
        break
