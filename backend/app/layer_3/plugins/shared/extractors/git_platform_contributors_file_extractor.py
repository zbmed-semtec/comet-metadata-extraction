"""
Platform-agnostic extraction plugins for Git-hosted repositories.

Each class extracts one schema.org/codemeta/maSMP property. These classes are abstract on their own (no client) -- each platform's collection.py mixes one of these with its concrete *BaseExtractor (e.g. GitHubBaseExtractor) to produce a runnable plugin.

Where a property has multiple Source (API, CITATION.cff, BibTeX, README, OpenAlex), each is collected independently with its own confidence score;
conflict resolution across Source happens later in merge_* steps.
"""

from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.types.person import Person
from app.layer_3.plugins.shared.types.online_account import OnlineAccount
from app.layer_3.plugins.shared.git_platform_base_extractor import GitPlatformBaseExtractor
from app.layer_3.plugins.shared.utils import parse_contributor_names

class GitPlatformContributorsFileExtractor(GitPlatformBaseExtractor):
    """schema:contributor from CONTRIBUTORS files (unstructured, lower confidence)"""

    extracts = {'https://schema.org/contributor'}
    source = Source.contributors_file
    name = "git_platform.contributors_file_extractor"

    def extract(self, context, state):
        client = self.get_client(context, state)
        md_contributors = []
        for file in client.get_contributors_candidate_files():
            content = file.get_content()
            if not content:
                continue
            for value in parse_contributor_names(content):
                if value.startswith("@"):
                    person = Person(account=OnlineAccount(username=value[1:], serviceHomepage="https://github.com"))
                else:
                    person = Person(name=value)
                md_contributors.append(person.to_jsonld_dict())
        if md_contributors:
            state.metadata_collector.collect(self.source, "https://schema.org/contributor", md_contributors, 0.7)

        return state
