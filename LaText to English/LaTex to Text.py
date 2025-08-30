from pylatexenc.latex2text import LatexNodes2Text
while True:
    def main():
        # Read the entire LaTeX equation as input (including line breaks)
        latex_equation = ""
        while True:
            line = input()
            if not line:
                break
            latex_equation += line + "\n"

        # Convert LaTeX to plain text
        plain_text = LatexNodes2Text().latex_to_text(latex_equation)

        # Print the result
        print(plain_text)

    if __name__ == "__main__":
        main()
