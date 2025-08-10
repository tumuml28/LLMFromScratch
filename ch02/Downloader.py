import urllib.request

url = ("https://en.wikisource.org/wiki/The_Verdict")

file_path = "TheVerdict.txt"
urllib.request.urlretrieve(url, file_path)