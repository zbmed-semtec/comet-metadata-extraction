from app.layer_3.plugins.bitbucket.bitbucket_base_extractor import BitbucketBaseExtractor
from app.layer_3.plugins.shared.sources import Source

class BitbucketLicenseExtractor(BitbucketBaseExtractor):
    """Extracts the license from Bitbucket."""

    name = "bitbucket.license_extractor"
    extracts = {'https://schema.org/license'}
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
                state.metadata_collector.collect(self.source, 'https://schema.org/license', obj, 0.95)
        except Exception:
            pass
        return state
