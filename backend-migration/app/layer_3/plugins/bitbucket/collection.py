from app.layer_3.plugins.bitbucket.bitbucket_base_extractor import BitbucketBaseExtractor
from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.json_files.connoss_json import GitPlatformConnossExtractor
from app.layer_3.plugins.shared.json_files.codemeta_json import GitPlatformCodemetaExtractor
from app.layer_3.plugins.shared.collection import (
    GitPlatformNameApiExtractor,
    GitPlatformDescriptionApiExtractor,
    GitPlatformUrlApiExtractor,
    GitPlatformCodeRepositoryExtractor,
    GitPlatformProgrammingLanguageExtractor,
    GitPlatformAuthorCffExtractor,
    GitPlatformLicenseFileExtractor,
    GitPlatformIdentifierCffExtractor,
    GitPlatformCitationCffExtractor,
    GitPlatformKeywordsExtractor,
    GitPlatformReadmeExtractor,
    GitPlatformVersionControlSystemExtractor,
    GitPlatformArchivedAtReadmeExtractor,
    GitPlatformContributorsApiExtractor,
    GitPlatformSoftwareVersionApiExtractor,
    GitPlatformHasSourceCodeExtractor,
    GitPlatformConditionsOfAccessExtractor,
    GitPlatformIsAccessibleForFreeExtractor,
    GitPlatformDateApiExtractor,
    GitPlatformIssueTrackerExtractor,
    GitPlatformChangelogExtractor,
    GitPlatformSoftwareRequirementExtractor,
    GitPlatformLicenseCopyrightHolderExtractor,
    GitPlatformStorageReqExtractor,
    GitPlatformDownloadUrlExtractor,
    GitPlatformDeveloperDocumentationExtractor,
    GitPlatformDocumentationPatternExtractor,
    GitPlatformNameCffExtractor,
    GitPlatformNameBibtexExtractor,
    GitPlatformDescriptionCffExtractor,
    GitPlatformUrlCffExtractor,
    GitPlatformAuthorOpenAlexExtractor,
    GitPlatformAuthorBibtexExtractor,
    GitPlatformLicenseCffExtractor,
    GitPlatformIdentifierReadmeExtractor,
    GitPlatformIdentifierBibtexExtractor,
    GitPlatformCitationBibtexExtractor,
    GitPlatformArchivedAtWaybackExtractor,
    GitPlatformArchivedAtSoftwareHeritageExtractor,
    GitPlatformContributorsFileExtractor,
    GitPlatformSoftwareVersionCffExtractor,
    GitPlatformDateCffExtractor,
    GitPlatformDocumentationReadmeExtractor,
    GitPlatformDocumentationCffExtractor,
)


class BitbucketNameExtractor(GitPlatformNameApiExtractor, BitbucketBaseExtractor):
    """Extracts the repository name from Bitbucket."""

    name = "bitbucket.name_extractor"


class BitbucketDescriptionExtractor(GitPlatformDescriptionApiExtractor, BitbucketBaseExtractor):
    """Extracts the repository description from Bitbucket."""

    name = "bitbucket.description_extractor"


class BitbucketUrlExtractor(GitPlatformUrlApiExtractor, BitbucketBaseExtractor):
    """Extracts the repository URL from Bitbucket."""

    name = "bitbucket.url_extractor"


class BitbucketCodeRepositoryExtractor(GitPlatformCodeRepositoryExtractor, BitbucketBaseExtractor):
    """Extracts the code repository URL from Bitbucket."""

    name = "bitbucket.code_repository_extractor"


class BitbucketProgrammingLanguageExtractor(GitPlatformProgrammingLanguageExtractor, BitbucketBaseExtractor):
    """Extracts programming languages from Bitbucket."""

    name = "bitbucket.programming_language_extractor"


class BitbucketAuthorExtractor(GitPlatformAuthorCffExtractor, BitbucketBaseExtractor):
    """Extracts authors from CITATION.cff on Bitbucket."""

    name = "bitbucket.author_extractor"


class BitbucketLicenseExtractor(GitPlatformLicenseFileExtractor, BitbucketBaseExtractor):
    """Extracts the license from Bitbucket."""

    name = "bitbucket.license_extractor"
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
        return super().extract(context, state)


class BitbucketIdentifierExtractor(GitPlatformIdentifierCffExtractor, BitbucketBaseExtractor):
    """Extracts identifiers from CITATION.cff on Bitbucket."""

    name = "bitbucket.identifier_extractor"


class BitbucketCitationExtractor(GitPlatformCitationCffExtractor, BitbucketBaseExtractor):
    """Extracts citation metadata from CITATION.cff on Bitbucket."""

    name = "bitbucket.citation_extractor"


class BitbucketKeywordsExtractor(GitPlatformKeywordsExtractor, BitbucketBaseExtractor):
    """Extracts repository keywords from Bitbucket."""

    name = "bitbucket.keywords_extractor"


class BitbucketReadmeExtractor(GitPlatformReadmeExtractor, BitbucketBaseExtractor):
    """Extracts the README from Bitbucket."""

    name = "bitbucket.readme_extractor"


class BitbucketVersionControlSystemExtractor(GitPlatformVersionControlSystemExtractor, BitbucketBaseExtractor):
    """Bitbucket supports both Git and (historically) Mercurial, so this may need to check the repo scm field rather than being hardcoded."""

    name = "bitbucket.version_control_system_extractor"


class BitbucketArchivedAtExtractor(GitPlatformArchivedAtReadmeExtractor, BitbucketBaseExtractor):
    """Extracts archived-at metadata from Bitbucket."""

    name = "bitbucket.archived_at_extractor"


class BitbucketContributorsExtractor(GitPlatformContributorsApiExtractor, BitbucketBaseExtractor):
    """Extracts contributors from Bitbucket."""

    name = "bitbucket.contributors_extractor"


class BitbucketReleaseNotesExtractor(BitbucketBaseExtractor):
    """Extracts release notes from Bitbucket releases."""

    name = "bitbucket.release_notes_extractor"
    extracts = {'https://schema.org/releaseNotes', 'https://codemeta.github.io/terms/releaseNotes'}
    source = Source.platform_api

    def extract(self, context, state):
        releases = self.get_client(context, state).get_releases()
        if releases:
            release_url = releases[0]['html_url']
            state.metadata_collector.collect("Platform API", 'https://schema.org/releaseNotes', release_url, 0.95)
            state.metadata_collector.collect("Platform API", 'https://codemeta.github.io/terms/releaseNotes', release_url, 0.95)
        return state


class BitbucketSoftwareVersionExtractor(GitPlatformSoftwareVersionApiExtractor, BitbucketBaseExtractor):
    """Extracts the software version from Bitbucket."""

    name = "bitbucket.software_version_extractor"

    def extract(self, context, state):
        client = self.get_client(context, state)
        releases = client.get_releases()
        version = releases[0]['tag_name'] if releases else None
        if not version:
            tags = client.get_tags()
            version = tags[0]['name'] if tags else None
        if version:
            state.metadata_collector.collect('Platform API', 'https://schema.org/softwareVersion', version, 0.95)
            state.metadata_collector.collect('Platform API', 'https://schema.org/version', version, 0.95)
        return super().extract(context, state)


class BitbucketHasSourceCodeExtractor(GitPlatformHasSourceCodeExtractor, BitbucketBaseExtractor):
    """Extracts source-code availability from Bitbucket."""

    name = "bitbucket.has_source_code_extractor"


class BitbucketConditionsOfAccessExtractor(GitPlatformConditionsOfAccessExtractor, BitbucketBaseExtractor):
    """Extracts conditions of access from Bitbucket."""

    name = "bitbucket.conditions_of_access_extractor"


class BitbucketIsAccessibleForFreeExtractor(GitPlatformIsAccessibleForFreeExtractor, BitbucketBaseExtractor):
    """Extracts free accessibility metadata from Bitbucket."""

    name = "bitbucket.is_accessible_for_free_extractor"


class BitbucketDateExtractor(GitPlatformDateApiExtractor, BitbucketBaseExtractor):
    """Extracts date metadata from Bitbucket."""

    name = "bitbucket.date_extractor"


class BitbucketIssueTrackerExtractor(GitPlatformIssueTrackerExtractor, BitbucketBaseExtractor):
    """Extracts the issue tracker URL from Bitbucket."""

    name = "bitbucket.issue_tracker_extractor"


class BitbucketChangelogExtractor(GitPlatformChangelogExtractor, BitbucketBaseExtractor):
    """Extracts the changelog URL from Bitbucket releases."""

    name = "bitbucket.changelog_extractor"
    source = Source.pattern

    def extract(self, context, state):
        repo = self.get_client(context, state).get_repository()
        if repo.get('has_releases') and 'html_url' in repo:
            state.metadata_collector.collect("Pattern", 'https://discovery.biothings.io/ns/maSMP/changeLog', f"{repo['html_url']}/releases", 0.75)
        return super().extract(context, state)


class BitbucketSoftwareRequirementExtractor(GitPlatformSoftwareRequirementExtractor, BitbucketBaseExtractor):
    """Extracts software requirements from Bitbucket."""

    name = "bitbucket.software_requirements_extractor"


class BitbucketLicenseCopyrightHolderExtractor(GitPlatformLicenseCopyrightHolderExtractor, BitbucketBaseExtractor):
    """Extracts the license copyright holder from Bitbucket."""

    name = "bitbucket.extract_copyright_year_and_holder"


class BitbucketStorageReqExtractor(GitPlatformStorageReqExtractor, BitbucketBaseExtractor):
    """Extracts storage requirements from Bitbucket."""

    name = "bitbucket.storage_requirement_extractor"


class BitbucketDownloadUrlExtractor(GitPlatformDownloadUrlExtractor, BitbucketBaseExtractor):
    """Extracts download URLs from Bitbucket."""

    name = "bitbucket.Bitbucket_download_url_extractor"


class BitbucketDeveloperDocumentationExtractor(GitPlatformDeveloperDocumentationExtractor, BitbucketBaseExtractor):
    """Extracts developer documentation URLs from Bitbucket."""

    name = "bitbucket.developer_documentation_extractor"


class BitbucketDocumentationExtractor(GitPlatformDocumentationPatternExtractor, BitbucketBaseExtractor):
    """Extracts documentation URLs from Bitbucket."""

    name = "bitbucket.documentation_extractor"


class BitbucketCodemetaExtractor(GitPlatformCodemetaExtractor, BitbucketBaseExtractor):
    """Extracts codemeta metadata from Bitbucket."""

    name = "bitbucket.codemeta_extractor"


class BitbucketConnossExtractor(GitPlatformConnossExtractor, BitbucketBaseExtractor):
    """Extracts ConnOSS metadata from Bitbucket."""

    name = "bitbucket.connoss_extractor"

class BitbucketNameCffExtractor(GitPlatformNameCffExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/name from Bitbucket (NameCffExtractor source)."""

    name = "bitbucket.name_cff_extractor"

class BitbucketNameBibtexExtractor(GitPlatformNameBibtexExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/name from Bitbucket (NameBibtexExtractor source)."""

    name = "bitbucket.name_bibtex_extractor"

class BitbucketDescriptionCffExtractor(GitPlatformDescriptionCffExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/description from Bitbucket (DescriptionCffExtractor source)."""

    name = "bitbucket.description_cff_extractor"

class BitbucketUrlCffExtractor(GitPlatformUrlCffExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/url from Bitbucket (UrlCffExtractor source)."""

    name = "bitbucket.url_cff_extractor"

class BitbucketAuthorOpenAlexExtractor(GitPlatformAuthorOpenAlexExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/author from Bitbucket (AuthorOpenAlexExtractor source)."""

    name = "bitbucket.author_open_alex_extractor"

class BitbucketAuthorBibtexExtractor(GitPlatformAuthorBibtexExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/author from Bitbucket (AuthorBibtexExtractor source)."""

    name = "bitbucket.author_bibtex_extractor"

class BitbucketLicenseCffExtractor(GitPlatformLicenseCffExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/license from Bitbucket (LicenseCffExtractor source)."""

    name = "bitbucket.license_cff_extractor"

class BitbucketIdentifierReadmeExtractor(GitPlatformIdentifierReadmeExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/identifier from Bitbucket (IdentifierReadmeExtractor source)."""

    name = "bitbucket.identifier_readme_extractor"

class BitbucketIdentifierBibtexExtractor(GitPlatformIdentifierBibtexExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/identifier from Bitbucket (IdentifierBibtexExtractor source)."""

    name = "bitbucket.identifier_bibtex_extractor"

class BitbucketCitationBibtexExtractor(GitPlatformCitationBibtexExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/citation from Bitbucket (CitationBibtexExtractor source)."""

    name = "bitbucket.citation_bibtex_extractor"

class BitbucketArchivedAtWaybackExtractor(GitPlatformArchivedAtWaybackExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/archivedAt from Bitbucket (ArchivedAtWaybackExtractor source)."""

    name = "bitbucket.archived_at_wayback_extractor"

class BitbucketArchivedAtSoftwareHeritageExtractor(GitPlatformArchivedAtSoftwareHeritageExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/archivedAt from Bitbucket (ArchivedAtSoftwareHeritageExtractor source)."""

    name = "bitbucket.archived_at_software_heritage_extractor"

class BitbucketContributorsFileExtractor(GitPlatformContributorsFileExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/contributor from Bitbucket (ContributorsFileExtractor source)."""

    name = "bitbucket.contributors_file_extractor"

class BitbucketSoftwareVersionCffExtractor(GitPlatformSoftwareVersionCffExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/softwareVersion, https://schema.org/version from Bitbucket (SoftwareVersionCffExtractor source)."""

    name = "bitbucket.software_version_cff_extractor"

class BitbucketDateCffExtractor(GitPlatformDateCffExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/datePublished from Bitbucket (DateCffExtractor source)."""

    name = "bitbucket.date_cff_extractor"

class BitbucketDocumentationReadmeExtractor(GitPlatformDocumentationReadmeExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/documentation from Bitbucket (DocumentationReadmeExtractor source)."""

    name = "bitbucket.documentation_readme_extractor"

class BitbucketDocumentationCffExtractor(GitPlatformDocumentationCffExtractor, BitbucketBaseExtractor):
    """Extracts https://schema.org/documentation from Bitbucket (DocumentationCffExtractor source)."""

    name = "bitbucket.documentation_cff_extractor"