#!/usr/bin/env python3
"""
Convert MathJax span elements to proper LaTeX delimiters for pandoc
"""
import re
import sys
from pathlib import Path

def convert_mathjax_html(html_content):
    """Convert MathJax HTML spans to LaTeX notation"""

    # Convert inline math: <span class="math inline">\(formula\)</span> -> $formula$
    html_content = re.sub(
        r'<span class="math inline">\\?\\\((.*?)\\?\\\)</span>',
        r'$\1$',
        html_content,
        flags=re.DOTALL
    )

    # Convert display math: <span class="math display">\[formula\]</span> -> $$formula$$
    html_content = re.sub(
        r'<span class="math display">\\?\\\[(.*?)\\?\\\]</span>',
        r'$$\1$$',
        html_content,
        flags=re.DOTALL
    )

    return html_content

if __name__ == "__main__":
    html_files = [
        "index.html", "preface.html", "r.html", "counting.html",
        "conditional-probability.html", "discrete-random-variables.html",
        "continuous-random-variables.html", "moment-generating-functions.html",
        "joint-distributions.html", "covariance-and-correlation.html",
        "beta-and-gamma.html", "limit-theorems-and-conditional-expectation.html",
        "markov-chains.html", "epilogue.html", "references.html"
    ]

    # Create temp directory for converted files
    temp_dir = Path("temp_converted")
    temp_dir.mkdir(exist_ok=True)

    for html_file in html_files:
        input_path = Path(html_file)
        if input_path.exists():
            content = input_path.read_text(encoding='utf-8')
            converted = convert_mathjax_html(content)
            output_path = temp_dir / html_file
            output_path.write_text(converted, encoding='utf-8')
            print(f"Converted: {html_file}")
        else:
            print(f"Warning: {html_file} not found", file=sys.stderr)

    print(f"\nConverted files are in {temp_dir}/")
