"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

import re
from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformLicenseCopyrightHolderExtractor(GitPlatformBaseExtractor):
    """extracts the copyright holder and year from the license file"""

    extracts = {"https://schema.org/copyrightHolder", "https://schema.org/copyrightYear"}
    source = Source.license_file
    name = "git_platform.license_copyright_extractor"

    def extract(self, context, state):
        
        pattern = re.compile(
            r'Copyright\s*(?:\(c\)|©|\(C\))?\s*'
            r'(\d{4}(?:\s*[-–,]\s*\d{4})*)\s*,?\s*'
            r'([^\n\r]+?)'
            r'(?:\s*\.?\s*(?:[Aa]ll [Rr]ights [Rr]eserved\.?)?)?$',
            re.MULTILINE | re.IGNORECASE
        )

        def extract_copyright_holder(text) -> tuple[str, str]:
            match = pattern.search(text)
            if match:
                year, holder = match.groups()
                return year, holder
            return None, None

        client = self.get_client(context, state)
        licenses = client.get_license_candidate_files()
        for license in licenses:
            year, holder = extract_copyright_holder(license.get_content() or "")
            if holder:
                state.metadata_collector.collect("License File", "https://schema.org/copyrightHolder", holder.strip(), 0.85)
            if year:
                year = int(year)
                state.metadata_collector.collect("License File", "https://schema.org/copyrightYear", year, 0.85)
                
        return state
