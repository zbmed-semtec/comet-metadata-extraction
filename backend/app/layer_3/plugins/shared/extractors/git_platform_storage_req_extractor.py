"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformStorageReqExtractor(GitPlatformBaseExtractor):
    """extracts the copyright holder and year from the license file"""

    extracts = {"https://schema.org/storageRequirements"}
    source = Source.platform_api
    name = "git_platform.storage_requirement_extractor"

    def extract(self, context, state):
        client = self.get_client(context, state)
        repo = client.get_repository()
        size = repo.get('size')
        if size:
            size = float(size)  # size in KB from GitHub API
            units = ['KB', 'MB', 'GB', 'TB', 'PB']
            divider = 1
            for unit in units:
                if size / divider < 1024:
                    break
                divider *= 1024
            sizeStr = f"{size / divider:.2f} {unit}"
            state.metadata_collector.collect('Platform API', "https://schema.org/storageRequirements", sizeStr, 0.95)
        return state
