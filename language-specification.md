# தமிழி Language Specification — Draft 0.1

**Status:** Draft; subject to community and language-design review.

## 1. Design goal

தமிழி is a Tamil-first programming language. Its control-flow grammar uses Tamil
postpositions and sentence patterns while retaining familiar mathematical operators.

## 2. Source files and encoding

- File extension: `.tmi`
- Encoding: UTF-8
- Comments: `#` to end of line (outside quoted strings)

## 3. Identifiers

Identifiers may use Tamil or English letters and digits, subject to identifier
rules. Tamil identifiers are intended to be first-class, not decorative labels.

## 4. Assignment

```text
வயது = 18
பெயர் = "அருண்"
```

`=` assigns a value. Equality comparison uses `==`.

## 5. Values

The prototype supports numbers, strings, Boolean values and an empty value:
- `உண்மை`
- `பொய்`
- `வெற்று`

The exact type system remains under design.

## 6. Operators

Arithmetic: `+ - * / // % **`

Comparisons: `== != < <= > >=`

Parentheses group expressions.

## 7. Output and input

```text
"வணக்கம்" என்று சொல்.
வயதை அச்சிடு.
"உங்கள் பெயர்?" என்று கேட்டு பெயரில் பெறு.
```

## 8. Conditional statement

```text
(வயது >= 18) என்றால்
    "வயது வந்தவர்" என்று சொல்.
இல்லையெனில்
    "சிறுவர்" என்று சொல்.
முடி
```

The `இல்லையெனில்` branch is optional.

## 9. While loop

```text
(எண்ணிக்கை <= 5) என்றிருக்கும் வரை
    எண்ணிக்கை = எண்ணிக்கை + 1
முடி
```

## 10. Blocks

Blocks are terminated by `முடி`. Nested blocks are supported by the parser design.

## 11. Planned, not yet implemented

Functions, lists, dictionaries, modules, classes, file I/O, exceptions, packages,
a formal type system, debugger and editor tooling are future features. They must
not be treated as implemented in version 0.1.
