# Security

When enabled, report vulnerabilities privately through [GitHub private vulnerability reporting](https://github.com/Austineimaz/workflow-check/security/advisories/new).
If the link is unavailable, do not post details publicly.
Include the Python version, revision, expected behaviour, impact and minimal
synthetic reproduction. Keep sensitive details out of public issues and logs.

Run a trusted copy against a trusted regular local file. Symlinks are followed
and concurrent path replacement can bypass file type checks. Avoid network
paths and untrusted paths, especially Windows UNC paths. Do not expose this
command as a service. The checker never runs workflow instructions. Passing
validation provides no assurance about credentials, safety or correctness.
