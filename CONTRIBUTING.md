# Contributing to CoMET-RS

Welcome! Thanks for your interest in contributing to **CoMET-RS**. Please read these guidelines before getting started.

Work happens in `backend-migration/`. The frontend under `frontend-migration/` is discontinued.

## Code of Conduct

This project follows our [Code of Conduct](CODE_OF_CONDUCT.md). Be respectful, constructive, and welcoming in all discussions, issues, and pull requests.

## How Can I Contribute?

### Reporting Bugs

Before opening an issue, search existing issues to check if the bug is already reported. When opening a new issue, include:

- A clear, descriptive title
- Steps to reproduce the behavior
- Expected vs. actual behavior
- Environment details (OS, Python version, CoMET-RS version or commit)
- The command or request you ran, and the schema and repository host involved

Report security vulnerabilities privately, as described in [SECURITY.md](SECURITY.md). Do not open a public issue for a vulnerability. Leave real tokens, `.env` files, and private repository contents out of the report.

### Suggesting Enhancements

Open a feature request explaining:

- The problem or use case
- Your proposed solution
- Any alternatives you considered

This includes a missing metadata field, a new schema, or a new forge.

## Development Setup

1. Fork the repository and clone your fork locally:

   ```bash
   git clone https://github.com/[your-username]/maSMP-metadata-extraction.git
   cd maSMP-metadata-extraction
   ```

2. Install dependencies (Python 3.10 or newer):

   ```bash
   cd backend-migration
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   pip install -e ".[dev]"
   ```

3. Run the test suite to verify everything works:

   ```bash
   pytest
   ```

A forge token or `LLM_API_KEY` is optional. Extraction runs without one. If you need a token for a private repository, put it in your shell or in `backend-migration/.env` (gitignored). See the [security guidelines](docs/security.md).

The API runs with:

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

## Pull Request Process

1. Create a new branch from `main` (`git checkout -b fix/short-description`).
2. Make your changes and add or update tests as needed. Plugins live under `app/layer_3/plugins/` and do not import FastAPI. Schema fields live in `schemas/*.yaml`.
3. Follow the project's code style. From `backend-migration/`:

   ```bash
   black .
   pytest
   ```

   Black uses line length 100, set in `pyproject.toml`.
4. Commit your changes using clear, concise messages. Leave `.env`, logs, and local result files unstaged.
5. Push your branch (`git push -u origin HEAD`) and open the pull request on GitHub, as described below. Update a page under `backend-migration/docs/` when the architecture or the API changes.

With write access, start from `git pull origin main`. On a fork, add the upstream remote once, then update `main` from it:

```bash
git remote add upstream https://github.com/zbmed-semtec/maSMP-metadata-extraction.git
git fetch upstream
git checkout main
git pull upstream main
```

### Open the pull request on GitHub

1. Push the branch with `git push -u origin HEAD`.
2. Open the repository on GitHub. After a recent push, GitHub shows a **Compare & pull request** button. You can also go to the **Pull requests** tab and choose **New pull request**.
3. Set the base repository to `zbmed-semtec/maSMP-metadata-extraction` and the base branch to `main`. Set the compare branch to the branch you just pushed. On a fork, the compare repository is your fork.
4. Choose **Create pull request**.
5. Write a short title that says why the change exists.
6. In the description, include:
   - What changed, and which schema, host, or endpoint it affects
   - A link to the related issue when there is one, with `Closes #123` so GitHub closes it on merge
   - That `pytest` passed in `backend-migration/`
7. Choose **Create pull request** again to open it.

After review comments, commit on the same branch and push again. The pull request on GitHub updates on its own. Reply on the pull request page when the comments are addressed.

## License

By contributing to **CoMET-RS**, you agree that your contributions will be licensed under the project's [LICENSE](LICENSE) (GPL-3.0).
