"""
Script to prune the evaluation dataset by removing entries with "Too Many Requests" answers.
"""

import json
import os

INPUT_FILE = "profile_data/evaluation_dataset.jsonl"
OUTPUT_FILE = "profile_data/evaluation_dataset.jsonl"

def prune_dataset(input_file: str, output_file: str):
    """
    Remove entries where the answer is "Too Many Requests".
    
    Args:
        input_file: Path to the input JSONL file
        output_file: Path to the output JSONL file (can be same as input)
    """
    # Read all lines
    valid_entries = []
    removed_count = 0
    
    with open(input_file, 'r', encoding='utf-8') as f:
        for line_num, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            
            try:
                entry = json.loads(line)
                # Check if answer is "Too Many Requests"
                if entry.get('answer') == "Too Many Requests":
                    removed_count += 1
                    print(f"Removed line {line_num}: {entry.get('question', 'Unknown')[:60]}...")
                else:
                    valid_entries.append(entry)
            except json.JSONDecodeError as e:
                print(f"Error parsing line {line_num}: {e}")
    
    # Write back valid entries
    with open(output_file, 'w', encoding='utf-8') as f:
        for entry in valid_entries:
            f.write(json.dumps(entry, ensure_ascii=False) + '\n')
    
    print(f"\n{'='*80}")
    print(f"Pruning complete!")
    print(f"Original entries: {len(valid_entries) + removed_count}")
    print(f"Removed entries: {removed_count}")
    print(f"Remaining entries: {len(valid_entries)}")
    print(f"Output file: {os.path.abspath(output_file)}")
    print(f"{'='*80}")

if __name__ == "__main__":
    prune_dataset(INPUT_FILE, OUTPUT_FILE)
