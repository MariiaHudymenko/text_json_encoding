import urllib.parse
import pyperclip

url = input("Введіть закодоване посилання: ")

decoded = urllib.parse.unquote(url)

print("\nДекодоване посилання:")
print(decoded)

pyperclip.copy(decoded)
print("\nПосилання скопійовано в буфер обміну")