"""
==============================================
       PLAYER CREDIT BATTLE GAME
==============================================

Game Description:
- Two players: A and B
- Each player starts with 100 credit points
- 5 rounds per game
- Symbols: letters (a-z, A-Z), digits (1-9), or special symbols (!, %, @, &, $)
- Symbol values:
    a-z → 1-26
    A-Z → 27-52
    1-9 → 1-9
    ! → 53, % → 54, @ → 55, & → 56, $ → 57
    0 → 0
- Players can only enter symbols if value ≤ current credit
- If credit = 0, only '0' allowed
- Higher value wins round → +1 point
- Draw → no points
- After 5 rounds, highest score wins; draw → optional rematch
==============================================
"""

# ---------------- Functions ----------------

def get_value(symbol):
    if symbol == '0':
        return 0
    if 'a' <= symbol <= 'z':
        return ord(symbol) - ord('a') + 1
    if 'A' <= symbol <= 'Z':
        return ord(symbol) - ord('A') + 27
    if symbol.isdigit() and symbol != '0':
        return int(symbol)
    special = {'!': 53, '%': 54, '@': 55, '&': 56, '$': 57}
    if symbol in special:
        return special[symbol]
    return -1

def is_valid(symbol, credit):
    if credit == 0:
        return symbol == '0'
    value = get_value(symbol)
    if value == -1:
        return False
    return value <= credit

def get_player_input(player, credit):
    while True:
        symbol = input(f"Player {player} 🎮, enter your symbol: ").strip()
        if is_valid(symbol, credit):
            return get_value(symbol), symbol
        else:
            print(f"❌ Invalid input or insufficient credit. Current credit: {credit}")

def print_round_info(round_no, credit, score, value_A, symbol_A, value_B, symbol_B):
    print("\n" + "="*40)
    print(f"🌟 Round {round_no} Results 🌟")
    print("="*40)
    print(f"Player A chose: {symbol_A} (Value: {value_A})")
    print(f"Player B chose: {symbol_B} (Value: {value_B})")
    if value_A > value_B:
        print("🏆 Player A wins this round!")
    elif value_B > value_A:
        print("🏆 Player B wins this round!")
    else:
        print("⚖️ This round is a draw!")
    print(f"Credits → A: {credit['A']} | B: {credit['B']}")
    print(f"Scores  → A: {score['A']} | B: {score['B']}")
    print("="*40 + "\n")

def play_game():
    credit = {'A': 100, 'B': 100}
    score = {'A': 0, 'B': 0}
    ROUNDS = 5

    for round_no in range(1, ROUNDS + 1):
        print(f"\n🎯 --- Round {round_no} --- 🎯")
        # Player A input
        if credit['A'] == 0:
            value_A, symbol_A = 0, '0'
        else:
            value_A, symbol_A = get_player_input('A', credit['A'])
        credit['A'] -= value_A

        # Player B input
        if credit['B'] == 0:
            value_B, symbol_B = 0, '0'
        else:
            value_B, symbol_B = get_player_input('B', credit['B'])
        credit['B'] -= value_B

        # Update scores
        if value_A > value_B:
            score['A'] += 1
        elif value_B > value_A:
            score['B'] += 1

        # Show round info visually
        print_round_info(round_no, credit, score, value_A, symbol_A, value_B, symbol_B)

    # End-of-game results
    print("🏁 === Final Result === 🏁")
    print(f"Final Scores → A: {score['A']} | B: {score['B']}")
    if score['A'] > score['B']:
        print("🎉 Player A wins the game! 🎉")
    elif score['B'] > score['A']:
        print("🎉 Player B wins the game! 🎉")
    else:
        print("🤝 The game is a draw! 🤝")
        rematch = input("Do you want a rematch? (y/n): ").lower()
        if rematch == 'y':
            play_game()

# ---------------- Start Game ----------------
if __name__ == "__main__":
    play_game()
