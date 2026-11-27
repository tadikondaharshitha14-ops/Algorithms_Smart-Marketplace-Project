class State:
    def __init__(self):
        self.next = {}
        self.link = -1
        self.length = 0


def build_automaton(text):
    states = [State()]
    last = 0

    for char in text:
        current = len(states)
        states.append(State())
        states[current].length = states[last].length + 1

        p = last

        while p != -1 and char not in states[p].next:
            states[p].next[char] = current
            p = states[p].link

        if p == -1:
            states[current].link = 0
        else:
            q = states[p].next[char]

            if states[p].length + 1 == states[q].length:
                states[current].link = q
            else:
                clone = len(states)
                states.append(State())

                states[clone].next = states[q].next.copy()
                states[clone].link = states[q].link
                states[clone].length = states[p].length + 1

                while p != -1 and states[p].next.get(char) == q:
                    states[p].next[char] = clone
                    p = states[p].link

                states[q].link = clone
                states[current].link = clone

        last = current

    return states


def search(states, pattern):
    current = 0

    for char in pattern:
        if char not in states[current].next:
            return False
        current = states[current].next[char]

    return True


text = "banana"
states = build_automaton(text)

print("Suffix Automaton")
print("Original String:", text)

print("\nStates and Transitions:")

for i, state in enumerate(states):
    print("State:", i)
    print("Length:", state.length)
    print("Suffix Link:", state.link)
    print("Transitions:", state.next)

print("\nSubstring Searching")

patterns = ["ana", "ban", "apple", "nan"]

for pattern in patterns:
    print(pattern, ":", search(states, pattern))

print("\nTotal States:", len(states))
print("Suffix Automaton created successfully!")
# Suffix Automaton vs Suffix Array

print("\nComparison")

suffix_array = sorted(range(len(text)), key=lambda i: text[i:])

print("Suffix Array:", suffix_array)
print("Suffix Automaton States:", len(states))

print("\nSuffix Array:")
print("- Stores sorted suffix positions.")
print("- Useful for substring searching.")

print("\nSuffix Automaton:")
print("- Stores states and transitions.")
print("- Recognises substrings efficiently.")

print("\nBoth structures support string searching.")