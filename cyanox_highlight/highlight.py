import re
import sys

# ANSI color codes for terminal highlighting
RESET = "\033[0m"
BRIGHT_RED = "\033[91m"
ORANGE = "\033[38;5;208m"
NEON_PURPLE = "\033[95m"
NEON_GREEN = "\033[92m"
CYAN_BLUE = "\033[96m"
YELLOW = "\033[93m"
BRIGHT_WHITE = "\033[97m"
GREY = "\033[90m"

STRING_RE = re.compile(r'"(?:\\.|[^"\\])*"')
KEYWORD_RE = re.compile(r'\b(let|def)\b')
TYPE_RE = re.compile(r'\bint\b')
WRITE_RE = re.compile(r'\bwrite(?=\s*\()')
FUNC_NAME_RE = re.compile(r'(?<!\w)([A-Za-z_]\w*)(?=\s*\()')
COMMENT_RE = re.compile(r'(#.*)$')


def colorize_line(line: str) -> str:
    # Highlight comments first, then strings, then keywords and function names.
    comment_match = COMMENT_RE.search(line)
    comment_text = ""
    if comment_match:
        comment_text = comment_match.group(1)
        line = line[: comment_match.start(1)]

    # Highlight strings and string delimiters separately
    def string_replacer(match):
        text = match.group(0)
        if len(text) >= 2 and text[0] == '"' and text[-1] == '"':
            content = text[1:-1]
            return f"{NEON_GREEN}\"{RESET}{CYAN_BLUE}{content}{RESET}{NEON_GREEN}\"{RESET}"
        return f"{CYAN_BLUE}{text}{RESET}"

    line = STRING_RE.sub(string_replacer, line)
    line = WRITE_RE.sub(f"{NEON_PURPLE}write{RESET}", line)
    line = TYPE_RE.sub(f"{BRIGHT_WHITE}int{RESET}", line)
    line = KEYWORD_RE.sub(lambda m: f"{BRIGHT_RED}{m.group(1)}{RESET}", line)

    def func_name_replacer(match):
        name = match.group(1)
        if name in {"write", "let", "def"}:
            return name
        return f"{YELLOW}{name}{RESET}"

    line = FUNC_NAME_RE.sub(func_name_replacer, line)

    if comment_text:
        line = f"{line}{GREY}{comment_text}{RESET}"
    return line


def highlight_file(path: str) -> None:
    try:
        with open(path, "r", encoding="utf-8") as source:
            for line in source:
                print(colorize_line(line.rstrip("\n")))
    except FileNotFoundError:
        print(f"File not found: {path}")
    except Exception as exc:
        print(f"Error highlighting file: {exc}")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python highlight.py <file.cn>")
        return
    highlight_file(sys.argv[1])


if __name__ == "__main__":
    main()
