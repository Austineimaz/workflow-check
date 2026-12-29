# Changelog

## Unreleased

- Added offline validation of trigger, numbered steps, inputs and outputs.
- Added line diagnostics for malformed items, duplicate sections and unsupported
  fence or comment markers, with separate exit codes for file errors.
- Added a synthetic documentation review example and automated tests.
- Reject ambiguous required headings and inline HTML comment openers.
- Limit documents to 10,000 lines and display up to 20 errors plus a notice.
- Add a build review example, boundary tests and a three-platform CI matrix.
