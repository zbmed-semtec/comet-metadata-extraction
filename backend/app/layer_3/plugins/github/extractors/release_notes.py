from app.layer_3.plugins.github.base_extractor import GitHubBaseExtractor
from app.layer_3.plugins.shared.sources import Source

class GitHubReleaseNotesExtractor(GitHubBaseExtractor):
    """Extracts release notes from GitHub releases."""

    name = "github.release_notes_extractor"
    extracts = {
        'https://schema.org/releaseNotes', 
        'https://codemeta.github.io/terms/releaseNotes'
        }
    source = Source.platform_api

    def extract(self, context, state):
        releases = self.get_client(context, state).get_releases()
        if releases:
            release_url = releases[0]['html_url']
            state.metadata_collector.collect("Platform API", 'https://schema.org/releaseNotes', release_url, 0.95)
            state.metadata_collector.collect("Platform API", 'https://codemeta.github.io/terms/releaseNotes', release_url, 0.95)
        return state
