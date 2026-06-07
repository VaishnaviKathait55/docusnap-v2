# Ties everything together: loads config, runs the summarization pipeline, and outputs results

import argparse
from loaders import load
from summarizer import summarize


def build_parser():
    parser = argparse.ArgumentParser(
        description="DocuSnap V2 — Summarise PDFs, URLs, or raw text using Groq + LangChain"
    )
    parser.add_argument(
        "--input",
        required=True,
        help="A PDF path, URL, or raw text string to summarise"
    )
    parser.add_argument(
        "--chunk-size",
        type=int,
        default=None,
        help="Override default chunk size (default: 3000)"
    )
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.chunk_size:
        import config
        config.CHUNK_SIZE = args.chunk_size
        print(f"Chunk size overridden to: {args.chunk_size}")

    print(f"Input: {args.input[:80]}{'...' if len(args.input) > 80 else ''}")

    try:
        text = load(args.input)

        if not text.strip():
            print("Error: No text could be extracted from the input.")
            return

        summary = summarize(text)

        print("\n" + "="*50)
        print("SUMMARY")
        print("="*50)
        print(summary)
        print("="*50 + "\n")

    except FileNotFoundError:
        print(f"Error: File not found — {args.input}")
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()