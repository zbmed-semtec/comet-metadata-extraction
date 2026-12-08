"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor

class GitPlatformDownloadUrlExtractor(GitPlatformBaseExtractor):
    """extracts the copyright holder and year from the license file"""

    extracts = {"https://schema.org/downloadUrl"}
    source = Source.platform_api
    name = "git_platform.download_url_extractor"
    
    def extract(self, context, state):
        download_url = self.get_client(context, state).get_download_url()
        if download_url:
            state.metadata_collector.collect("Platform API", "https://schema.org/downloadUrl", download_url, 0.95)
        return state
