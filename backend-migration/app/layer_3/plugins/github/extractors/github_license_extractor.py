from app.layer_3.plugins.github.base_extractor import GitHubBaseExtractor
from app.layer_3.plugins.shared.sources import Source

class GitHubLicenseExtractor(GitHubBaseExtractor):
    """Extracts the license from GitHub."""

    name = "github.license_extractor"
    source = Source.platform_api

    def extract(self, context, state):
        try:
            spdx_id = self.get_client(context, state).get_license()
            if spdx_id:
                obj = {
                    "@type": "CreativeWork",
                    "name": spdx_id,
                    "url": f"https://spdx.org/licenses/{spdx_id}.html",
                }
                state.metadata_collector.collect("Platform API", 'https://schema.org/license', obj, 0.95)
        except Exception:
            pass
        return state
