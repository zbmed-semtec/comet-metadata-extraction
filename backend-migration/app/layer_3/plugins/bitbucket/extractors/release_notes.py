from app.layer_3.plugins.bitbucket.bitbucket_base_extractor import BitbucketBaseExtractor
from app.layer_3.plugins.shared.sources import Source

class BitbucketReleaseNotesExtractor(BitbucketBaseExtractor):
    """Extracts release notes from Bitbucket releases."""

    name = "bitbucket.release_notes_extractor"
    extracts = {'https://schema.org/releaseNotes', 'https://codemeta.github.io/terms/releaseNotes'}
    source = Source.platform_api

    def extract(self, context, state):
        releases = self.get_client(context, state).get_releases()
        if releases:
            release_url = releases[0]['html_url']
            state.metadata_collector.collect(self.source, 'https://schema.org/releaseNotes', release_url, 0.95)
            state.metadata_collector.collect(self.source, 'https://codemeta.github.io/terms/releaseNotes', release_url, 0.95)
        return state
