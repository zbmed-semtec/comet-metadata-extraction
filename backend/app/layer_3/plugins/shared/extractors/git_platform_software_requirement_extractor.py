"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor
from app.layer_3.plugins.shared.utils import dependency_files

class GitPlatformSoftwareRequirementExtractor(GitPlatformBaseExtractor):
    
    extracts = {'https://schema.org/softwareRequirements'}
    source = Source.platform_api
    name = "git_platform.software_requirement_extractor"

    def extract(self, context, state):
        client = self.get_client(context, state)
        files = client.list_contents()
        found = []
        for file in files:
            if file.name.lower() in dependency_files:
                download_url = client.get_file(file.path).get_html_url(client)
                if download_url:
                    found.append(download_url)
        if len(found) > 0:
            state.metadata_collector.collect("Platform API", 'https://schema.org/softwareRequirements', found, 0.95)
        return state
