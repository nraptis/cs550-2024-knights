from logic import *

AKnight = Symbol("A is a Knight")
AKnave = Symbol("A is a Knave")

BKnight = Symbol("B is a Knight")
BKnave = Symbol("B is a Knave")

CKnight = Symbol("C is a Knight")
CKnave = Symbol("C is a Knave")

# These are the universal rules.
# A has to be either a knight or a knave.
# A cannot be both a knight and knave.
universal = And(
    Or(AKnight, AKnave),
    Not(And(AKnight, AKnave)),
    Or(BKnight, BKnave),
    Not(And(BKnight, BKnave)),
    Or(CKnight, CKnave),
    Not(And(CKnight, CKnave))
)

# Puzzle 0
# A says "I am both a knight and a knave."
astm0 = And(AKnight, AKnave)
knowledge0 = And(
    # TODO
    universal,
    Implication(AKnight, astm0),
    Implication(AKnave, Not(astm0))
)

# Puzzle 1
# A says "We are both knaves."
# B says nothing.
astm1 = And(AKnave, BKnave)
knowledge1 = And(
    universal,
    Implication(AKnight, astm1),
    Implication(AKnave, Not(astm1))
)

# Puzzle 2
# A says "We are the same kind."
# B says "We are of different kinds."
astm2 = Or(And(AKnight, BKnight), And(AKnave, BKnave))
bstm2 = Or(And(AKnight, BKnave), And(AKnave, BKnight))
knowledge2 = And(
    universal,
    Implication(AKnight, astm2),
    Implication(AKnave, Not(astm2)),
    Implication(BKnight, bstm2),
    Implication(BKnave, Not(bstm2))
)

# Puzzle 3
# A says either "I am a knight." or "I am a knave.", but you don't know which.
# B says "A said 'I am a knave'."
# B says "C is a knave."
# C says "A is a knight."
astm3 = Or(AKnight, AKnave)
b1stm3 = And(
    Implication(AKnight, AKnave),
    Implication(AKnave, AKnave)
)
b2stm3 = CKnave
cstm3 = AKnight

knowledge3 = And(
    universal,

    # A says either "I am a knight." or "I am a knave.", but you don't know which.
    Implication(AKnight, astm3),
    Implication(AKnave, Not(astm3)),

    # B says "A said 'I am a knave'."
    Implication(BKnight, b1stm3),
    Implication(BKnave, Not(b1stm3)),

    # B says "C is a knave."
    Implication(BKnight, b2stm3),
    Implication(BKnave, Not(b2stm3)),

    # C says "A is a knight."
    Implication(CKnight, cstm3),
    Implication(CKnave, Not(cstm3)),
)

def main():
    symbols = [AKnight, AKnave, BKnight, BKnave, CKnight, CKnave]
    puzzles = [
        ("Puzzle 0", knowledge0),
        ("Puzzle 1", knowledge1),
        ("Puzzle 2", knowledge2),
        ("Puzzle 3", knowledge3)
    ]
    for puzzle, knowledge in puzzles:
        print(puzzle)
        if len(knowledge.conjuncts) == 0:
            print("    Not yet implemented.")
        else:
            for symbol in symbols:
                if model_check(knowledge, symbol):
                    print(f"    {symbol}")


if __name__ == "__main__":
    main()
