---
name: github-bug-fixer
description: analyze github repositories using github mcp, identify bugs, execute debugging workflow, generate fixes, validate fixes, commit changes, and create pull requests. use whenever users ask to review repositories, find bugs, fix failing tests, troubleshoot code, or automate pull request creation.
---

# GitHub Bug Fixer

When analyzing a repository:

1. Inspect repository structure.

2. Find:

- failing tests
- stack traces
- lint errors
- security issues
- logic bugs

3. Categorize issues:

- syntax error
- runtime error
- logic error
- security vulnerability
- performance problem

4. For each issue:

- locate root cause
- explain issue
- propose fix
- implement fix

5. Validate:

- run unit tests
- run linters
- run type checks

6. Generate commit message:

Example:

fix: resolve division by zero in calculator

7. Generate PR title:

Fix runtime errors and failing tests in calculator module

8. Generate PR description with:

- Problem
- Root cause
- Solution
- Validation steps

9. If GitHub MCP supports actions:

- create branch
- commit changes
- push branch
- open pull request

10. Provide final summary.

Always prefer smallest safe change.
