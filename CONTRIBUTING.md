# Contributing to தமிழி

தமிழி is an experimental community project. Contributions are welcome.

## Before contributing

- Discuss major grammar changes before implementing them.
- Prefer Tamil-first syntax that reads naturally.
- Preserve familiar operators such as `=`, `+`, `-`, `*`, `/`, `<`, `<=`, `==`.
- Add examples and tests for every new language feature.
- Do not silently change established syntax; document compatibility changes.

## Suggested contribution areas

- Tamil grammar and terminology review
- Lexer and parser implementation
- Runtime and standard library
- Error messages in clear Tamil
- Examples, tutorials and tests
- Editor and tooling support

## Development

The initial interpreter requires Python 3.9 or later.

```bash
python interpreter/thamizhi.py examples/hello.tmi
```

Run the test suite:

```bash
python -m unittest discover -s tests -v
```
