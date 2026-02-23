# Resume Analyzer

A Python CLI tool that compares your resume against a job description using Claude API and generates a detailed gap analysis report.

## Setup

1. Clone the repository:
   ```
   git clone https://github.com/Dee4GitHub/resume-analyzer.git
   cd resume-analyzer
   ```
   
2. Create a virtual environment and install dependencies:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install anthropic python-docx
   ```

3. Set your Anthropic API key - create a '.env' file in the project root:
   ANTHROPIC_API_KEY=your-api-key-here


## Usage

Run the analyzer:
   ```
   python analyzer.py --resume path/to/resume.md --job path/to/job.txt
   ```

   To save the report to a file:
   ```
   python analyzer.py --resume path/to/resume.md --job path/to/job.txt --output report.md
   ```


## Supported File Formats

- '.txt' - plain text
- '.md' - markdown
- '.docx' - Microsoft Word

