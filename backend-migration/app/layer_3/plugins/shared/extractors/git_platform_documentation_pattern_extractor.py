"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformDocumentationPatternExtractor(GitPlatformBaseExtractor):
    """schema:documentation - looks for dedicated documentation files/directories
    in the repo root (docs/, DOCUMENTATION.md, mkdocs.yml, ...)"""

    extracts = {'https://schema.org/documentation'}
    source = Source.pattern
    name = "git_platform.documentation_pattern_extractor"

    # top-level files that indicate documentation
    doc_filenames = {
        'documentation.md',
        'documentation.rst',
        'documentation.txt',
        'documentation',
        'docs.md',
        'docs.rst',
        'docs.txt',
        'usage.md',
        'usage.rst',
        'usage.txt',
        'guide.md',
        'guide.rst',
        'manual.md',
        'manual.rst',
    }

    # directories whose mere presence strongly suggests documentation
    doc_dirnames = {
        'docs',
        'doc',
        'documentation',
        'wiki',
        'guides',
        'manual',
    }

    # config files that indicate a documentation-generator/site is in use
    doc_tool_filenames = {
        'mkdocs.yml',
        'mkdocs.yaml',
        '_config.yml',       # Jekyll
        'book.toml',         # mdBook
        'docusaurus.config.js',
        'docusaurus.config.ts',
        '.readthedocs.yml',
        '.readthedocs.yaml',
        'vuepress.config.js',
        'nextra.config.js',
        'typedoc.json',
        'jsdoc.json',
        '.jsdoc.json',
    }

    def extract(self, context, state):
        client = self.get_client(context, state)
        found = set()

        for entry in client.list_contents():
            name_lower = entry.name.lower()
            if entry.is_dir and name_lower in self.doc_dirnames:
                dir_url = entry.get_html_url(client)
                if dir_url:
                    found.add(dir_url)
            elif not entry.is_dir and (
                name_lower in self.doc_filenames or name_lower in self.doc_tool_filenames
            ):
                doc_file = client.get_file(entry.path)
                html_url = doc_file.get_html_url(client)
                if html_url:
                    found.add(html_url)

        if found:
            state.metadata_collector.collect(
                self.source, "https://schema.org/documentation", list(found), 0.85
            )

        return state
