# தமிழி (THAMIZHI)

**A Tamil-native programming language — early open-source prototype**

தமிழி is an experimental programming language designed around Tamil sentence structure.
Its first interpreter is implemented in Python, but Python is an implementation tool:
தமிழி source programs use தமிழி syntax and are not Python programs.

## Current status

- Version: 0.1 prototype
- Status: experimental; syntax may change
- Source extension: `.tmi`
- Initial implementation: Python 3.9+

## Quick start

```bash
python interpreter/thamizhi.py examples/hello.tmi
```

## Example

```text
எண்ணிக்கை = 1

(எண்ணிக்கை <= 5) என்றிருக்கும் வரை
    எண்ணிக்கை-ஐ அச்சிடு.
    எண்ணிக்கை = எண்ணிக்கை + 1
முடி

(எண்ணிக்கை > 5) என்றால்
    "முடிந்தது" என்று சொல்.
இல்லையெனில்
    "தொடர்கிறது" என்று சொல்.
முடி
```

## Project principles

1. Tamil sentence structure is the grammatical foundation.
2. Familiar arithmetic and comparison operators remain available.
3. Tamil identifiers are first-class.
4. The interpreter and language specification are developed as independent project components.
5. The project welcomes Tamil speakers, educators, students and programmers.

## Documentation

- [Language specification](docs/language-specification.md)
- [Syntax guide](docs/syntax.md)
- [Contributing](CONTRIBUTING.md)

## License

MIT. See [LICENSE](LICENSE).

## Important

This is an early prototype, not a stable or production-ready language. Review the specification and test the interpreter before relying on it for important work.
