#!/bin/bash
# Example conversion script
# Edit this file with your specific HTML files and settings

set -e  # Exit on error

echo "Starting HTML to EPUB conversion with MathML..."

# Step 1: Convert MathJax HTML
echo "Step 1: Converting MathJax notation..."
python3 convert_mathjax.py

# Step 2: Copy images and resources
echo "Step 2: Copying images and resources..."
# Adjust these paths based on your source files
cp *.png temp_converted/ 2>/dev/null || true
cp -r images/ temp_converted/ 2>/dev/null || true
cp -r bookdown-demo_files/ temp_converted/ 2>/dev/null || true

# Step 3: Convert to EPUB
echo "Step 3: Converting to EPUB with Pandoc..."
cd temp_converted

pandoc \
  index.html preface.html chapter1.html chapter2.html \
  -f html+tex_math_dollars \
  -t epub3 \
  --mathml \
  --toc \
  --toc-depth=3 \
  --css=../style-enhanced.css \
  --metadata title="My Book Title" \
  --metadata author="Author Name" \
  --metadata language="en-US" \
  --epub-cover-image=cover.png \
  -o ../MyBook.epub

cd ..

echo "✓ Conversion complete! EPUB created: MyBook.epub"
echo "Open with: open MyBook.epub"
