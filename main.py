import os
from concurrent.futures import ThreadPoolExecutor

from search import search_in_file


def main():

    keyword = input("Enter keyword to search: ")

    folder = "files"

   
    files = [os.path.join(folder, file) for file in os.listdir(folder)]

    results = []

    with ThreadPoolExecutor(max_workers=3) as executor:

        futures = [
            executor.submit(search_in_file, file, keyword)
            for file in files
        ]

        for future in futures:
            results.extend(future.result())

    print("\nSearch Results")
   

    if results:

        for filename, line_no, text in results:

            print(f"File : {filename}")
            print(f"Line : {line_no}")
            print(f"Text : {text}")
            print()

    else:
        print("Keyword not found.")


if __name__ == "__main__":
    main()