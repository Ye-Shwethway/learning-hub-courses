# OWASP Essentials in Plain Terms

## Explain

The OWASP Top 10 is a field guide to how web applications actually get broken. Three families cover most real incidents, and all three are about boundaries. Injection: user input is pasted into a command — an SQL query, a shell line — so the input stops being data and becomes instructions. A login form that builds `WHERE name = '<input>'` lets an attacker type `' OR '1'='1` and change the question the database answers. Cross-site scripting (XSS): user input is pasted into a page as HTML or JavaScript, so one visitor's text runs as code in another visitor's browser, stealing sessions or acting as them. Broken access control: the server forgets to check who is asking, so changing an ID in a URL from your record to someone else's just works.

Notice the shared shape: data crosses into a context where it is interpreted as something more powerful — code, markup, or authority. The fixes match the shape. For injection, parameterised queries keep data and command separate forever; the database never parses the value as SQL. For XSS, output encoding escapes text for the page context so `<script>` displays as harmless characters. For access control, every request re-checks identity and permission on the server, never trusting that the UI hid the button.

For the Creator's systems — staff forms, the bot's web endpoints, any small dashboard — these are not abstract. A form field that reaches a spreadsheet formula, a name rendered into an HTML confirmation, an admin action reachable by guessing a URL: each is one of the three families wearing local clothes.

<!-- page -->

## Example

```python
def find_patient_query(patient_id):
    sql = "SELECT * FROM patients WHERE id = ?"
    return sql, (int(patient_id),)

print(find_patient_query("42"))
try:
    print(find_patient_query("42 OR 1=1"))
except ValueError:
    print("rejected: not a number")
```

## Trace

The SQL text is fixed and contains a `?` placeholder; the value travels separately as a parameter tuple. First call converts `"42"` to the integer 42 and returns the pair — the database binds the value as data, never as syntax. Second call tries the classic injection string, and `int()` rejects it before any query exists. Two defences are visible: parameterisation makes injection structurally impossible, and type validation refuses nonsense early. Either alone helps; together they are the habit to build.

<!-- page -->

## Watch out

- Escaping quotes by hand is not parameterisation. Use placeholders; let the driver separate data from command.
- Hiding an admin button is not access control. The server must check permission on every request.
- XSS can be stored: the payload sits in your database and fires for every staff member who views the page.
- Error messages that echo raw input or SQL help attackers tune their payloads. Log detail, show generic errors.

## Key Points

- Injection, XSS and broken access control are data crossing into code, markup or authority.
- Parameterised queries for injection; output encoding for XSS; server-side checks for access.
- Validate types early as a second layer, never as the only layer.
- Every form field, URL ID and rendered name in our own tools deserves the same three questions.
