# HTML to EPUB with MathML Converter

Convert HTML books with MathJax mathematical notation to beautiful EPUB3 files with proper MathML rendering.

## The Problem

Academic books and technical documents are often published as HTML with mathematical formulas rendered using [MathJax](https://www.mathjax.org/). While these display perfectly in web browsers, converting them to EPUB format for offline reading presents challenges:

- EPUB readers don't support JavaScript (MathJax won't work)
- Direct conversion often shows raw LaTeX code like `$x+y$` instead of rendered math
- Standard conversion tools don't properly handle MathJax notation

## The Solution

This toolkit converts MathJax HTML to EPUB3 with proper MathML that renders beautifully in modern e-readers like Apple Books, Calibre, and Thorium Reader.

## Features

✅ **Perfect Math Rendering** - Converts MathJax to MathML for native rendering
✅ **Enhanced Code Styling** - Gray backgrounds for code blocks with syntax highlighting
✅ **Visible Links** - Clear styling with icons for external links (🔗) and YouTube (▶️)
✅ **Proper Table of Contents** - Multi-level TOC with all chapters and sections
✅ **Dark Mode Support** - Automatic styling for dark mode readers
✅ **All Images Preserved** - Keeps diagrams, plots, and figures

## Quick Start

### Requirements

- Python 3
- [Pandoc](https://pandoc.org/) 2.0+

Install Pandoc:
```bash
# macOS
brew install pandoc

# Linux
sudo apt-get install pandoc

# Or download from https://pandoc.org/installing.html
```

### Basic Usage

1. **Convert MathJax HTML to LaTeX format**:

```bash
python3 convert_mathjax.py
```

Edit `convert_mathjax.py` to list your HTML files in order.

2. **Generate EPUB**:

```bash
cd temp_converted

pandoc *.html \
  -f html+tex_math_dollars \
  -t epub3 \
  --mathml \
  --toc \
  --toc-depth=3 \
  --css=../style-enhanced.css \
  --metadata title="Your Book Title" \
  --metadata author="Author Name" \
  --epub-cover-image=cover.png \
  -o ../YourBook.epub
```

3. **Open in your favorite e-reader!**

```bash
open YourBook.epub  # macOS
```

## How It Works

### The Magic Ingredient

The key is using `-f html+tex_math_dollars` which tells Pandoc to recognize `$...$` as math in HTML:

1. **Python script** converts MathJax spans: `<span class="math inline">\(x+y\)</span>` → `$x+y$`
2. **Pandoc recognizes** `$x+y$` as math (thanks to `+tex_math_dollars` extension)
3. **Pandoc converts** to MathML:
   ```xml
   <math xmlns="http://www.w3.org/1998/Math/MathML">
     <mrow><mi>x</mi><mo>+</mo><mi>y</mi></mrow>
   </math>
   ```
4. **E-readers render** as beautiful mathematical notation ✨

### Enhanced Styling

The included `style-enhanced.css` provides:

- **Code blocks**: Light gray background (`#f5f5f5`) with borders
- **Inline code**: Subtle background for `inline code`
- **Output blocks**: White background with green left border
- **Links**: Blue, underlined with emoji icons
- **Dark mode**: Auto-adjusting colors for dark mode readers

## File Structure

```
html-to-epub-mathml/
├── convert_mathjax.py           # MathJax to LaTeX converter
├── style-enhanced.css           # Enhanced CSS for code and links
├── README.md                    # This file
└── Converting-HTML-to-EPUB-with-MathML.md  # Detailed documentation
```

## Detailed Documentation

See [Converting-HTML-to-EPUB-with-MathML.md](Converting-HTML-to-EPUB-with-MathML.md) for:
- Complete step-by-step guide
- Troubleshooting common issues
- Advanced customization options
- Technical explanation of the conversion process

## Example

This toolkit was successfully used to convert a complete Probability textbook (originally built with R Bookdown) from HTML to EPUB with:
- Perfect rendering of hundreds of mathematical formulas
- 10 chapters with proper TOC
- R code blocks with syntax highlighting
- All images and diagrams preserved
- Working links to YouTube videos and external resources

## Recommended E-Readers

For best MathML support:
- **Apple Books** (macOS/iOS) - Excellent MathML rendering ⭐
- **Calibre** - Good support with proper configuration
- **Thorium Reader** - Modern EPUB3 reader
- **Adobe Digital Editions** - Decent MathML support

## Troubleshooting

### Math shows as `$2+2$` in EPUB reader

**Cause**: Pandoc didn't convert the math to MathML.

**Solution**: Make sure you're using `-f html+tex_math_dollars`. Without the `+tex_math_dollars` extension, pandoc treats `$` as literal text!

### Images not showing

**Cause**: Images weren't copied to the temp directory.

**Solution**:
```bash
cp *.png bookdown-demo_files/ temp_converted/
```

### TOC incomplete or missing chapters

**Cause**: Pandoc merged multiple HTML files.

**Solution**: You may need to manually edit the `nav.xhtml` file inside the EPUB (it's just a ZIP file). See detailed docs for instructions.

## Contributing

Contributions welcome! Please feel free to submit issues or pull requests.

## License

MIT License - feel free to use and modify for your projects.

## Acknowledgments

- Built for converting R Bookdown books to EPUB
- Inspired by the need to read academic materials offline with proper math rendering
- Uses [Pandoc](https://pandoc.org/) for the conversion heavy lifting

## See Also

- [Pandoc Documentation](https://pandoc.org/MANUAL.html)
- [EPUB3 Specification](https://www.w3.org/publishing/epub3/)
- [MathML Documentation](https://developer.mozilla.org/en-US/docs/Web/MathML)

---

**Made with ❤️ for math lovers who want to read offline**
