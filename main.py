from cli import build_parser
from prompts import REWRITE_PROMPT
from agent import rewrite_text

def main():
    args = build_parser().parse_args()

    text = args.text
    tone = args.tone

    rewritten_text = rewrite_text(text, tone)

    print("\n Rewritten text:\n")
    print(rewritten_text)

if __name__ == "__main__":
    main()
