#!/usr/bin/env python3
import argparse
import sys

def main():
    usage_text = """psych_picker.py [-h] [--mode {digit,whole,both}] [--top N] [--output FILE] [--verbose]
                       [-g {4,6,9,10}] [-b] [-s THRESHOLD] [file]

Examples:
  1. Score an existing file and save ALL ranked numbers (Default):
     python3 psych_picker.py sample_numbers.txt -m digit -o results.txt

  2. Save only the absolute BEST results (highest score tied):
     python3 psych_picker.py random_numbers.txt -m digit -b -o best_only.txt

  3. Save only numbers that scored above 50:
     python3 psych_picker.py random_numbers.txt -m digit -s 50 -o high_scores.txt

  4. Generate all 6-digit combinations sequentially:
     python3 psych_picker.py -g 6"""

    parser = argparse.ArgumentParser(
        description="Human Psychology Number Picker & Combo Generator v3",
        usage=usage_text,
        formatter_class=argparse.RawDescriptionHelpFormatter
    )

    # Core Arguments (Changed short flag to -m to prevent parsing bugs)
    parser.add_argument('file', nargs='?', help="Input file containing numbers to score")
    parser.add_argument('--mode', '-m', choices=['digit', 'whole', 'both'], default='digit', help="Scoring mode")
    parser.add_argument('--top', type=int, default=None, help="Number of top results to output (Omitting this prints ALL numbers)")
    parser.add_argument('--output', '-o', default='result.txt', help="Output file for scored numbers (default: result.txt)")
    parser.add_argument('--verbose', '-v', action='store_true', help="Verbose terminal stdout output")

    # Feature Arguments
    parser.add_argument('-g', type=int, choices=[4, 6, 9, 10], help="Generation Mode: Create all combinations of 4, 6, 9, or 10-digit numbers")
    parser.add_argument('-b', '--best', action='store_true', help="Filter and output ONLY the absolute best matching score results")
    parser.add_argument('-s', '--score-thresh', type=float, default=None, help="Output only numbers scoring EQUAL TO or ABOVE this threshold (e.g., -s 50)")

    args = parser.parse_args()

    # ---- USE CASE 1: GENERATION MODE (-g) ----
    if args.g is not None:
        digits = args.g
        output_file = "random_numbers.txt"
        print(f"==============================================================")
        print(f"  GENERATION MODE: ALL {digits}-DIGIT COMBINATIONS")
        print(f"==============================================================")
        print(f" -> Computing and writing to '{output_file}'...")

        start = 10**(digits - 1)
        end = 10**digits

        try:
            with open(output_file, 'w') as f:
                for num in range(start, end):
                    f.write(f"{num}\n")
            print(f" -> Success! Every single {digits}-digit combo saved seamlessly.")
            print(f"==============================================================")
        except Exception as e:
            print(f"Error writing to file: {e}")
        return

    # ---- USE CASE 2: SCORING MODE ----
    if not args.file:
        parser.print_help()
        sys.exit(1)

    try:
        with open(args.file, 'r') as f:
            lines = [line.strip() for line in f if line.strip()]
    except Exception as e:
        print(f"Error reading input file '{args.file}': {e}")
        sys.exit(1)

    valid_numbers = [line for line in lines if line.isdigit()]
    if not valid_numbers:
        print("Error: No valid numeric data found in the input file.")
        sys.exit(1)

    # Core Scoring Configuration
    digit_scores = {'7': 10, '3': 8, '9': 7, '1': 6, '8': 4, '2': 4, '4': 3, '6': 3, '5': 2, '0': 1}
    scored_list = []

    for num_str in valid_numbers:
        score = 0.0
        unique_digits = set(num_str)
        length = len(num_str)

        base_score = sum(digit_scores.get(d, 0) for d in num_str)
        score += base_score

        if '7' in unique_digits:
            score += 5.0

        if len(unique_digits) == length:
            score += 8.0
        else:
            score -= (length - len(unique_digits)) * 5.0

        odds = sum(1 for d in num_str if int(d) % 2 != 0)
        if 0.4 <= (odds / length) <= 0.7:
            score += 4.0

        reason_str = "has 7 (top digit)" if '7' in unique_digits else "standard distribution"
        if len(unique_digits) == length:
            reason_str += ", all unique digits"

        scored_list.append((num_str, score, reason_str, base_score))

    # Sort array descending by score
    scored_list.sort(key=lambda x: x[1], reverse=True)

    # ---- APPLY FILTERS ----
    filtered_list = scored_list

    # 1. Score Threshold Filter (-s)
    if args.score_thresh is not None:
        filtered_list = [item for item in filtered_list if item[1] >= args.score_thresh]

    # 2. Best Match Filter (-b)
    if args.best and filtered_list:
        max_score = filtered_list[0][1]
        filtered_list = [item for item in filtered_list if item[1] == max_score]

    # 3. Dynamic Slice Limit Filter (--top)
    slice_limit = args.top if args.top is not None else len(filtered_list)
    final_results = filtered_list[:slice_limit]

    # ---- VERBOSE STDOUT DISPLAY ----
    if args.verbose:
        print(f"==============================================================")
        print(f"  HUMAN PSYCHOLOGY NUMBER PICKER  v3")
        print(f"==============================================================")
        print(f"  Input                 : {args.file}")
        print(f"  Output                : {args.output}")
        print(f"  Threshold Filter (-s) : {args.score_thresh if args.score_thresh else 'None'}")
        print(f"  Best Only Filter (-b) : {args.best}")
        print(f"  Final Written Count   : {len(final_results)}")
        print(f"--------------------------------------------------------------")
        if final_results:
            print(f"  TOP SELECTED PREVIEWS (STDOUT)")
            print(f"--------------------------------------------------------------")
            for idx, item in enumerate(final_results[:10], start=1):
                print(f"#{idx:<4} {item[0]:<14} {item[1]:<6.1f} {item[2]}")
            print(f"--------------------------------------------------------------")
        print(f"  Score stats (Full Dataset):")
        print(f"    Best    : {scored_list[0][1]:.1f}  ({scored_list[0][0]})")
        print(f"    Worst   : {scored_list[-1][1]:.1f}  ({scored_list[-1][0]})")
        print(f"==============================================================")

    # ---- CLEAN LINE-BY-LINE FILE WRITER ----
    try:
        with open(args.output, 'w') as f:
            for idx, item in enumerate(final_results, start=1):
                f.write(f"#{idx}. {item[0]}\n")
        print(f"Clean ranked output ({len(final_results)} entries) saved to -> '{args.output}'")
    except Exception as e:
        print(f"Error writing to output file: {e}")

if __name__ == "__main__":
    main()
