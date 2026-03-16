from cli import build_parser

def main():
    args = build_parser().parse_args()
    print(args.text, args.tone)

if __name__ == "__main__":
    main()
