import re

def search_in_file(filename, keyword):

    matches = []

    try:
        with open(filename, "r") as file:

            for line_no, line in enumerate(file, start=1):

                if re.search(keyword, line, re.IGNORECASE):
                    matches.append((filename, line_no, line.strip()))

    except FileNotFoundError:
        print(f"{filename} not found.")

    except Exception as e:
        print(e)

    return matches