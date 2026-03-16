from cli import build_parser
from rewritter import rewrite_text

def main():
    args = build_parser().parse_args()

    text = args.text
    tone = args.tone

    rewritten_text = rewrite_text(text, tone)

    print("\nRewritten text:\n")
    print(rewritten_text)

if __name__ == "__main__":
    main()
