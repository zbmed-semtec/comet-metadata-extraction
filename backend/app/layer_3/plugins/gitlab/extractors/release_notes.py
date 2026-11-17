from app.layer_3.plugins.gitlab.gitlab_base_extractor import GitLabBaseExtractor
from app.layer_3.plugins.shared.sources import Source

class GitLabReleaseNotesExtractor(GitLabBaseExtractor):
    """Extracts release notes from GitLab releases."""

    name = "gitlab.release_notes_extractor"
    extracts = {'https://schema.org/releaseNotes', 'https://codemeta.github.io/terms/releaseNotes'}
    source = Source.platform_api

    def extract(self, context, state):
        result = self.get_client(context, state).get_releases()
        if isinstance(result, list) and len(result) > 0:
            url = result[0].get('_links', {}).get('self')
            if url:
                state.metadata_collector.collect("Platform API", 'https://schema.org/releaseNotes', url, 0.95)
                state.metadata_collector.collect("Platform API", 'https://codemeta.github.io/terms/releaseNotes', url, 0.95)
        return state
