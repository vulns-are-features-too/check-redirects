# Check URLs for redirects

```
$ ./check_redirects.py -h
Usage:
  ./check_redirects.py URL [URLS]...
  echo URL | ./check_redirects.py
  cat urls.txt | ./check_redirects.py
```

URLs passed arguments

```
$ ./check_redirects.py 'https://tinyurl.com/26vw4c9r'
0. https://tinyurl.com/26vw4c9r
1. https://redirect.viglink.com?u=https%3A%2F%2Fgoogle.com%2F&key=a7e37b5f6ff1de9cb410158b1013e54a&prodOvrd=RAC&opt=false
2. https://google.com/
```

```
$ ./check_redirects.py 'https://tinyurl.com/26vw4c9r' asdf 'http://google.com'
0. https://tinyurl.com/26vw4c9r
1. https://redirect.viglink.com?u=https%3A%2F%2Fgoogle.com%2F&key=a7e37b5f6ff1de9cb410158b1013e54a&prodOvrd=RAC&opt=false
2. https://google.com/

Failed to check asdf:
Invalid URL 'asdf': No scheme supplied. Perhaps you meant https://asdf?

0. http://google.com/
```

Single URL passed into prompt

```
$ ./check_redirects.py
URL: https://tinyurl.com/26vw4c9r
0. https://tinyurl.com/26vw4c9r
1. https://redirect.viglink.com?u=https%3A%2F%2Fgoogle.com%2F&key=a7e37b5f6ff1de9cb410158b1013e54a&prodOvrd=RAC&opt=false
2. https://google.com/
```

URLs from a file

```
$ cat urls.txt
https://tinyurl.com/26vw4c9r
http://google.com
$ cat urls.txt | ./check_redirects.py
0. https://tinyurl.com/26vw4c9r
1. https://redirect.viglink.com?u=https%3A%2F%2Fgoogle.com%2F&key=a7e37b5f6ff1de9cb410158b1013e54a&prodOvrd=RAC&opt=false
2. https://google.com/

0. http://google.com/
```
