# Input Validation and Output Encoding

## Explain

Never trust form input — not because staff are malicious, but because input arrives from browsers, bots, typos, pasted text and yesterday's cached page alike. Validation asks, at the boundary, whether each value is the right type, in the right range, and one of the allowed choices. A quantity must be a positive whole number within a sane cap; a category must be on the allowlist of real categories; a date must parse as a date. Allowlists beat blocklists: listing what is permitted fails closed when something new appears, while listing what is forbidden fails open against the first trick you did not imagine.

Validation alone is not enough, because legitimate text can still be dangerous in the wrong context. A patient name or remark containing `<`, `>` or quotes is valid data, yet pasted raw into an HTML confirmation page it becomes markup — the XSS family from the OWASP lesson. Output encoding is the matching defence: when text is placed into HTML, escape it (`html.escape` in Python) so the browser displays characters instead of interpreting them. The same principle applies to spreadsheet cells beginning with `=`, which Excel may treat as formulas, and to filenames built from user text.

The discipline is: validate on the way in for correctness, encode on the way out for the destination context, and store the original text unchanged in between. Mangling data at input time — stripping characters 'to be safe' — corrupts real names and still misses context-specific dangers. Each output context gets its own encoding, applied at the last moment.

For staff forms this pays off daily: quantities that cannot be negative or absurd, categories that always match the workbook, remarks that display safely in confirmations and PDFs, and errors that tell staff exactly which field to fix.

<!-- page -->

## Example

```python
import html

def clean_remark(text):
    return html.escape(text.strip(), quote=True)

print(clean_remark('  Dose <5mg> & "review"  '))
print(clean_remark("Normal remark"))
```

## Trace

The first remark contains angle brackets, an ampersand and quotes. After stripping outer spaces, `html.escape` converts `<` to `&lt;`, `>` to `&gt;`, `&` to `&amp;` and quotes to `&quot;`, so a browser renders the literal text instead of parsing tags. The second remark passes through unchanged, which is the point: encoding is invisible for ordinary text and only neutralises characters that carry meaning in HTML. The stored remark stays original; only this HTML-bound copy is escaped.

<!-- page -->

## Watch out

- Client-side validation is a courtesy for honest users; attackers skip the browser. Always re-validate on the server.
- Blocklists ('reject if it contains script') fail open. Allowlists ('must be one of these categories') fail closed.
- Beware spreadsheet formula injection: a cell starting with `=`, `+` or `@` can execute as a formula in Excel.
- Do not strip characters from stored data to 'sanitise' it — you corrupt real text and still miss output contexts.

## Key Points

- Validate type, range and allowlist membership at the server boundary; never trust the browser.
- Encode on output for the specific context — HTML escaping for pages, care with spreadsheet formulas.
- Store original text; apply encoding at the last moment, per destination.
- Clear field-level errors help staff fix honest mistakes fast.
