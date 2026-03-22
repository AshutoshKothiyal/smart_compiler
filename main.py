import lexer as l
import myparser as p
from scorer import compute_score, performance

def compile_file(filename):

    with open(filename,"r",encoding="utf-8") as f:
        code = f.read()

    p.reset()
    l.lex_errors = 0
    l.lex_error_chars.clear()
    l.lexer.lineno = 1

    l.lexer.input(code)
    for _ in l.lexer:
        pass

    try:
        p.parser.parse(code)
    except:
        pass

    loc = len([line for line in code.split('\n') if line.strip()])

    lexical = l.lex_errors
    syntax = p.stats['syntax']
    semantic = p.stats['semantic']

    score = compute_score(lexical, syntax, semantic, loc)
    perf = performance(score)

    # ===== BEAUTIFIED OUTPUT =====
    print("\n" + "="*50)
    print("        🧠 SMART COMPILER REPORT")
    print("="*50)

    print("\n📁 File Analyzed :", filename)
    print("📏 Lines of Code :", loc)

    print("\n🔍 Error Summary")
    print("-"*50)
    print(f"Lexical Errors   : {lexical}")
    print(f"Syntax Errors    : {syntax}")
    print(f"Semantic Errors  : {semantic}")

    print("\n📊 Evaluation")
    print("-"*50)
    print(f"Final Score      : {score} / 100")
    print(f"Performance      : {perf}")

    print("\n💡 Interpretation")
    print("-"*50)

    if score >= 85:
        print("Excellent code quality with minimal issues.")
    elif score >= 70:
        print("Good code, but some improvements are needed.")
    elif score >= 50:
        print("Average code quality. Multiple issues detected.")
    else:
        print("Poor code quality. Significant improvements required.")

    print("\n" + "="*50 + "\n")


if __name__ == "__main__":
    compile_file("input.txt")