import os
import markdown

def generate_resume():
    current_dir = os.path.dirname(os.path.abspath(__file__))

    input_md = os.path.join(current_dir, "..", "resume.md")
    output_html = os.path.join(current_dir, "..", "index.html")

    css_path = os.path.join(current_dir, "template.css")

    if not os.path.exists(input_md):
        print(f" Error: resume.md not found at {input_md}")
        return 
    
    with open(input_md, "r", encoding="utf-8") as f:
        md_text = f.read()

    css_text = ""
    if os.path.exists(css_path):
        with open(css_path, "r", encoding="utf-8") as f:
            css_text = f.read()

    else:
        print(f" Warning!: template.css not found at {css_path}")

    html_content = markdown.markdown(md_text)

    html_template = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Generated Resume</title>
    <style>
{css_text}
    </style>
</head>
<body>
{html_content}
</body>
</html>"""

    with open(output_html, "w", encoding="utf-8") as f:
        f.write(html_template)

    print(f" Success! Your resume has been generated at: {os.path.abspath(output_html)}")

if __name__ == "__main__":
    generate_resume()                                    