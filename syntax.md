# தமிழி Syntax Quick Reference — Draft 0.1

| Purpose | Syntax |
|---|---|
| Assignment | `வயது = 18` |
| Output | `"வணக்கம்" என்று சொல்.` |
| Print expression | `வயதை அச்சிடு.` |
| Input | `"பெயர்?" என்று கேட்டு பெயரில் பெறு.` |
| If | `(வயது >= 18) என்றால்` |
| Else | `இல்லையெனில்` |
| While | `(எண்ணிக்கை < 5) என்றிருக்கும் வரை` |
| End block | `முடி` |
| Boolean true | `உண்மை` |
| Boolean false | `பொய்` |
| Empty value | `வெற்று` |

## Example: classify a mark

```text
மதிப்பெண் = 82

(மதிப்பெண் >= 90) என்றால்
    "மிகச் சிறப்பு" என்று சொல்.
இல்லையெனில் (மதிப்பெண் >= 75) என்றால்
    "நன்று" என்று சொல்.
இல்லையெனில்
    "மேலும் பயிற்சி செய்" என்று சொல்.
முடி
```

Note: `இல்லையெனில் (condition) என்றால்` is a proposed syntax form and may not yet be supported by the prototype parser. Use a nested `என்றால்` block inside `இல்லையெனில்` for the current prototype.
