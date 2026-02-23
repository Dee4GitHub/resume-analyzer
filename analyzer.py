import argparse
import os
import sys
from pathlib import Path

import anthropic
from file_reader import read_file
from prompts import build_analysis_prompt

def get_api_key():
    """Get the Antropic API key from environment  or .env file."""
    api_key = os.environ.get('ANTHROPIC_API_KEY')

    if not api_key:
        env_path = Path(__file__).parent / '.env'
        if env_path.exists():
            for line in env_path.read_text().splitlines():
                if line.startswith('ANTHROPIC_API_KEY='):
                    api_key = line.split('=',1)[1].strip()
                    break
    
    if not api_key:
        print("Error: ANTHROPIC_API_KEY not found.")
        sys.exit(1) 
    return api_key

def analyze(resume_text, job_text, api_key):
    """Send resue and job description to Claude for analysis."""
    client = anthropic.Anthropic(api_key = api_key)
    prompt = build_analysis_prompt(resume_text, job_text)

    print("Analyzing with Claude...")

    message = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=4096,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return message.content[0].text
    

def main():
    parser = argparse.ArgumentParser(
        description='Analyze a resume against a job description using Claude AI.')
    parser.add_argument('--resume', "-r", required=True, help='Path to the resume file.')
    parser.add_argument('--job', "-j", required=True, help='Path to the job description file.')
    parser.add_argument('--output', "-o", default=None, help='Path to save report.')
    args = parser.parse_args()

    # Check files exist
    if not Path(args.resume).exists():
        print (f"Error: Resume file not found: {args.resume}")
        sys.exit(1)
    if not Path(args.job).exists():
        print (f"Error: Job description file not found: {args.job}")
        sys.exit(1) 
    
    # Read files
    print(f"Reading resume:{args.resume}")
    resume_text = read_file(args.resume)

    print(f"Reading job description:{args.job}")
    job_text = read_file(args.job)
    
    # Analyze
    api_key = get_api_key()
    report = analyze(resume_text, job_text, api_key)

    # Output
    if args.output:
        Path(args.output).write_text(report, encoding='utf-8')
        print(f"Report saved to {args.output}")
    else:
        sys.stdout.buffer.write(report.encode('utf-8'))

if __name__ == "__main__":
    main()

    