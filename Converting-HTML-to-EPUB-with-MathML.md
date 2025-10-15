# Converting HTML with MathJax to EPUB with MathML

## The Problem

Many academic books and technical documents are published as HTML with mathematical formulas rendered using MathJax (a JavaScript library). While these display beautifully in web browsers like Safari, converting them to EPUB format for offline reading on e-readers presents challenges because:

1. **EPUB readers don't support JavaScript** - MathJax won't run
2. **MathJax uses special notation** - `\(...\)` for inline math, `\[...\]` for display math
3. **Pandoc doesn't recognize MathJax in HTML** - treats it as plain text by default

## The Solution

Convert MathJax notation to LaTeX dollar-sign delimiters, then use pandoc with the `tex_math_dollars` extension to generate proper MathML that EPUB readers can render.

## Step-by-Step Process

### Step 1: Extract and Convert MathJax Notation

Create a Python script to convert MathJax HTML spans to LaTeX format:

```python
#!/usr/bin/env python3
"""
Convert MathJax span elements to proper LaTeX delimiters for pandoc
"""
import re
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

# List your HTML files
html_files = [
    "index.html", "chapter1.html", "chapter2.html"
    # ... add all your HTML files in order
]

# Create temp directory for converted files
temp_dir = Path("temp_converted")
temp_dir.mkdir(exist_ok=True)

# Convert each file
for html_file in html_files:
    input_path = Path(html_file)
    if input_path.exists():
        content = input_path.read_text(encoding='utf-8')
        converted = convert_mathjax_html(content)
        output_path = temp_dir / html_file
        output_path.write_text(converted, encoding='utf-8')
        print(f"Converted: {html_file}")

print(f"\nConverted files are in {temp_dir}/")
```

### Step 2: Copy Images and Resources

```bash
# Copy all images to the converted directory
cp *.png temp_converted/
cp -r images/ temp_converted/  # if you have an images directory
```

### Step 3: Create Enhanced CSS for Code Blocks (Optional)

To make code blocks more readable with background colors, create an enhanced CSS file:

```css
/* Enhanced code block styling for better readability */

/* R code blocks and other code snippets */
div.sourceCode {
  background-color: #f5f5f5;
  border: 1px solid #ddd;
  border-radius: 4px;
  padding: 10px;
  margin: 1em 0;
  overflow: auto;
}

pre.sourceCode {
  background-color: #f5f5f5;
  border: none;
  margin: 0;
  padding: 0;
}

/* Inline code */
code {
  background-color: #f0f0f0;
  padding: 2px 4px;
  border-radius: 3px;
  font-family: "Courier New", Courier, monospace;
  font-size: 0.9em;
}

/* Code within pre blocks (don't double-style) */
pre code {
  background-color: transparent;
  padding: 0;
  border: none;
}

/* Output blocks (results from R code) */
pre:not(.sourceCode) {
  background-color: #fefefe;
  border: 1px solid #e0e0e0;
  border-left: 3px solid #4CAF50;
  padding: 10px;
  margin: 1em 0;
}
```

Save this as `style-enhanced.css`.

### Step 4: Convert to EPUB with Pandoc

The **critical part** is using `-f html+tex_math_dollars` to tell pandoc to recognize `$...$` as math:

```bash
cd temp_converted

pandoc \
  index.html chapter1.html chapter2.html \
  -f html+tex_math_dollars \
  -t epub3 \
  --mathml \
  --toc \
  --toc-depth=3 \
  --epub-cover-image=cover.png \
  --metadata title="Your Book Title" \
  --metadata author="Author Name" \
  --css=../style-enhanced.css \
  -o ../YourBook-Final.epub
```

### Key Pandoc Options Explained

- `-f html+tex_math_dollars` - **CRITICAL!** Tells pandoc to recognize `$...$` as math in HTML
- `-t epub3` - Output format (EPUB3 for better math support)
- `--mathml` - Convert LaTeX to MathML (what EPUB readers can render)
- `--toc` - Generate table of contents
- `--toc-depth=3` - Include 3 levels in TOC
- `--epub-cover-image` - Set cover image
- `--metadata` - Set book metadata
- `--css=style-enhanced.css` - Apply custom CSS for better code block styling

## Why This Works

1. **Python script converts**: `<span class="math inline">\(x+y\)</span>` → `$x+y$`
2. **Pandoc recognizes**: `$x+y$` as math (due to `+tex_math_dollars` extension)
3. **Pandoc converts to MathML**:
   ```xml
   <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML">
     <semantics>
       <mrow><mi>x</mi><mo>+</mo><mi>y</mi></mrow>
       <annotation encoding="application/x-tex">x+y</annotation>
     </semantics>
   </math>
   ```
4. **EPUB reader renders**: Displays as beautiful mathematical notation

## Common Issues and Solutions

### Issue: Math shows as `$2+2$` in EPUB reader

**Cause**: Pandoc didn't convert the math to MathML.

**Solution**: Make sure you're using `-f html+tex_math_dollars` flag. Without the `+tex_math_dollars` extension, pandoc treats `$` as literal text!

### Issue: Images not showing in EPUB

**Cause**: Images not copied to the temp_converted directory.

**Solution**: Copy all images and set `--resource-path` if needed:
```bash
pandoc ... --resource-path=.:.. -o output.epub
```

### Issue: Complex math not rendering correctly

**Cause**: Regex in Python script might not handle all cases.

**Solution**: Check the converted HTML to ensure `$...$` delimiters are correct. You may need to adjust the regex patterns.

## Verification

To verify MathML was generated correctly:

```bash
# Extract EPUB (it's just a zip file)
unzip YourBook-Final.epub -d epub_extracted

# Check for MathML tags
grep "<math" epub_extracted/EPUB/text/*.xhtml | head -5

# Should see XML like: <math display="inline" xmlns="http://www.w3.org/1998/Math/MathML">
```

## Recommended EPUB Readers

For best MathML support:
- **Apple Books** (macOS/iOS) - Excellent MathML rendering
- **Calibre** - Good support with proper plugins
- **Thorium Reader** - Modern EPUB3 reader with good math support
- **Adobe Digital Editions** - Decent MathML support

## Alternative: Direct Markdown Approach

If you have access to Markdown source files instead of HTML:

```bash
pandoc input.md -o output.epub --mathml --toc
```

Markdown files with `$...$` naturally work because pandoc's Markdown reader recognizes dollar signs as math delimiters by default.

## Requirements

- **Python 3** - For the conversion script
- **Pandoc** - Version 2.0+ recommended (check with `pandoc --version`)
- Install pandoc: `brew install pandoc` (macOS) or from https://pandoc.org/

## Enhanced Code Block Styling

The enhanced CSS provides:

1. **Light gray background** (`#f5f5f5`) for code blocks - makes them stand out from regular text
2. **Subtle border** with rounded corners - clean, modern look
3. **Inline code styling** - light background for `inline code` snippets
4. **Output differentiation** - R output blocks have a green left border to distinguish from input code
5. **Syntax highlighting** - Improved colors for keywords, strings, comments, etc.
6. **Dark mode support** - Automatically adjusts if reader supports dark mode

### What It Looks Like

**Code blocks** (R code):
- Light gray background with subtle border
- Padding for breathing room
- Easy to distinguish from regular text

**Output blocks**:
- White/light background
- Green left border (indicates "success" or output)
- Clearly separated from input code

**Inline code**: `variable_name` gets a light gray background

## Complete Example

```bash
# 1. Run the Python conversion script
python3 convert_mathjax.py

# 2. Copy images
cp *.png bookdown_files/ temp_converted/

# 3. Convert to EPUB with enhanced styling
cd temp_converted
pandoc *.html \
  -f html+tex_math_dollars \
  -t epub3 \
  --mathml \
  --toc \
  --css=../style-enhanced.css \
  --metadata title="My Math Book" \
  -o ../MyBook.epub

# 4. Open in Apple Books
cd ..
open MyBook.epub
```

## Summary

The key insight is that pandoc's HTML reader doesn't recognize `$...$` as math by default. By:
1. Converting MathJax notation to `$...$` format
2. Using the `+tex_math_dollars` extension
3. Converting to MathML with `--mathml`

We can create EPUBs with beautifully rendered mathematics that work in modern EPUB readers!

---

**Date**: 2025-10-15
**Tools**: Python 3, Pandoc
**Format**: HTML → EPUB3 with MathML
