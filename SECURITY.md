# Security

This candidate is under private review. No public reporting channel is live.
During review, use the private channel through which you received the build.
Do not post vulnerability details in issues, pull requests or public logs.

For public release, maintainers must enable and verify GitHub private
vulnerability reporting. Once enabled, open the repository's Security
tab and select Report a vulnerability. Include the revision, Python version,
impact and a minimal synthetic input. Omit secrets and customer data.

Run a trusted copy against a trusted regular local file. Symlinks are followed
and concurrent path replacement can bypass file type checks. Avoid network
paths and untrusted paths, especially Windows UNC paths. Do not expose this
command as a service. The checker never runs workflow instructions. Passing
validation provides no assurance about credentials, safety or correctness.
