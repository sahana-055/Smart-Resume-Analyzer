import argparse
import json
from analyzer.core import extract_text, analyze_text


def main():
    parser = argparse.ArgumentParser(description='Smart Resume Analyzer - minimal CLI')
    parser.add_argument('file', help='Path to resume file (.txt)')
    parser.add_argument('--keywords', nargs='*', help='Optional list of keywords to score against')
    args = parser.parse_args()

    text = extract_text(args.file)
    result = analyze_text(text, args.keywords)
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
