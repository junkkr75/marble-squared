import pathlib, re, sys
s=pathlib.Path('index.html').read_text()
checks={'title':'Marble Squared' in s,'og':'og-image.png' in s,'levels':s.count('par')>20,'no_todo':'TODO' not in s}
print(checks); sys.exit(0 if all(checks.values()) else 1)
