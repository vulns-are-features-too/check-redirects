#!/usr/bin/python3

import sys
from os import isatty
from requests import get


def check(url: str) -> bool:
    """Check a single URL

    Args:
        url: the URL

    Returns:
        Whether the check was successful
    """
    try:
        res = get(url, allow_redirects=True)
        res.raise_for_status()
        for i, his in enumerate(res.history):
            print(f"{i}. {his.url}")
        return True
    except Exception as err:
        print(f"Failed to check {url}:", file=sys.stderr)
        print(err, file=sys.stderr)
        return False


def check_multiple(urls) -> bool:
    """Check multiple URLs

    Args:
        urls: list of URLs

    Returns:
        Whether all checks were successful
    """
    ok = True
    ok &= check(urls[0])
    for url in urls[1:]:
        print()
        ok &= check(url)
    return ok


def get_urls_from_pipe():
    urls = []
    while True:
        try:
            url = input()
            urls.append(url)
        except EOFError:
            return urls


def main(argv) -> bool:
    match argv:
        case [cmd, "-h" | "--help"]:
            print("Usage:")
            print(f"  {cmd} URL [URLS]...")
            print(f"  echo URL | {cmd}")
            print(f"  cat urls.txt | {cmd}")
            return True
        case [_]:
            if isatty(sys.stdin.fileno()):
                return check(input("URL: "))
            else:
                return check_multiple(get_urls_from_pipe())
        case [_, url]:
            return check(url)
        case [_, *urls]:
            return check_multiple(urls)
        case _:
            raise Exception("bruh")


if __name__ == "__main__":
    main(sys.argv) or exit(1)
