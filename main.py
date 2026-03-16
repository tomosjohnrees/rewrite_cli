from cli import build_parser
from prompts import REWRITE_PROMPT

def main():
    args = build_parser().parse_args()
    print(args.text, args.tone)
    print(REWRITE_PROMPT)

if __name__ == "__main__":
    main()
