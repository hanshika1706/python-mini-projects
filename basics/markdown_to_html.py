try:
    import markdown
except ImportError:
    raise SystemExit("Install the dependency with: pip install -r requirements.txt")

source = input("Enter Markdown: ")
print(markdown.markdown(source))
