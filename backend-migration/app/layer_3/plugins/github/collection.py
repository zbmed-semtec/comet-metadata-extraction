from app.layer_3.plugins.github.github_base_extractor import GitHubBaseExtractor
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


class GitHubNameExtractor(GitPlatformNameApiExtractor, GitHubBaseExtractor):
    """Extracts the repository name from GitHub."""

    name = "github.name_extractor"


class GitHubDescriptionExtractor(GitPlatformDescriptionApiExtractor, GitHubBaseExtractor):
    """Extracts the repository description from GitHub."""

    name = "github.description_extractor"


class GitHubUrlExtractor(GitPlatformUrlApiExtractor, GitHubBaseExtractor):
    """Extracts the repository URL from GitHub."""

    name = "github.url_extractor"


class GitHubCodeRepositoryExtractor(GitPlatformCodeRepositoryExtractor, GitHubBaseExtractor):
    """Extracts the code repository URL from GitHub."""

    name = "github.code_repository_extractor"


class GitHubProgrammingLanguageExtractor(GitPlatformProgrammingLanguageExtractor, GitHubBaseExtractor):
    """Extracts programming languages from GitHub."""

    name = "github.programming_language_extractor"


class GitHubAuthorExtractor(GitPlatformAuthorCffExtractor, GitHubBaseExtractor):
    """Extracts authors from CITATION.cff on GitHub."""

    name = "github.author_extractor"


class GitHubLicenseExtractor(GitPlatformLicenseFileExtractor, GitHubBaseExtractor):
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
        return super().extract(context, state)


class GitHubIdentifierExtractor(GitPlatformIdentifierCffExtractor, GitHubBaseExtractor):
    """Extracts identifiers from CITATION.cff on GitHub."""

    name = "github.identifier_extractor"


class GitHubCitationExtractor(GitPlatformCitationCffExtractor, GitHubBaseExtractor):
    """Extracts citation metadata from CITATION.cff on GitHub."""

    name = "github.citation_extractor"


class GitHubKeywordsExtractor(GitPlatformKeywordsExtractor, GitHubBaseExtractor):
    """Extracts repository keywords from GitHub."""

    name = "github.keywords_extractor"


class GitHubReadmeExtractor(GitPlatformReadmeExtractor, GitHubBaseExtractor):
    """Extracts the README from GitHub."""

    name = "github.readme_extractor"


class GitHubVersionControlSystemExtractor(GitPlatformVersionControlSystemExtractor, GitHubBaseExtractor):
    """Extracts the repository version control system."""

    name = "github.version_control_system_extractor"


class GitHubArchivedAtExtractor(GitPlatformArchivedAtReadmeExtractor, GitHubBaseExtractor):
    """Extracts archived-at metadata from GitHub."""

    name = "github.archived_at_extractor"


class GitHubContributorsExtractor(GitPlatformContributorsApiExtractor, GitHubBaseExtractor):
    """Extracts contributors from GitHub."""

    name = "github.contributors_extractor"


class GitHubReleaseNotesExtractor(GitHubBaseExtractor):
    """Extracts release notes from GitHub releases."""

    name = "github.release_notes_extractor"
    extracts = {'https://schema.org/releaseNotes', 'https://codemeta.github.io/terms/releaseNotes'}
    source = Source.platform_api

    def extract(self, context, state):
        releases = self.get_client(context, state).get_releases()
        if releases:
            release_url = releases[0]['html_url']
            state.metadata_collector.collect("Platform API", 'https://schema.org/releaseNotes', release_url, 0.95)
            state.metadata_collector.collect("Platform API", 'https://codemeta.github.io/terms/releaseNotes', release_url, 0.95)
        return state


class GitHubSoftwareVersionExtractor(GitPlatformSoftwareVersionApiExtractor, GitHubBaseExtractor):
    """Extracts the software version from GitHub."""

    name = "github.software_version_extractor"


class GitHubHasSourceCodeExtractor(GitPlatformHasSourceCodeExtractor, GitHubBaseExtractor):
    """Extracts source-code availability from GitHub."""

    name = "github.has_source_code_extractor"


class GitHubConditionsOfAccessExtractor(GitPlatformConditionsOfAccessExtractor, GitHubBaseExtractor):
    """Extracts conditions of access from GitHub."""

    name = "github.conditions_of_access_extractor"


class GitHubIsAccessibleForFreeExtractor(GitPlatformIsAccessibleForFreeExtractor, GitHubBaseExtractor):
    """Extracts free accessibility metadata from GitHub."""

    name = "github.is_accessible_for_free_extractor"


class GitHubDateExtractor(GitPlatformDateApiExtractor, GitHubBaseExtractor):
    """Extracts date metadata from GitHub."""

    name = "github.date_extractor"


class GitHubIssueTrackerExtractor(GitPlatformIssueTrackerExtractor, GitHubBaseExtractor):
    """Extracts the issue tracker URL from GitHub."""

    name = "github.issue_tracker_extractor"


class GitHubChangelogExtractor(GitPlatformChangelogExtractor, GitHubBaseExtractor):
    """Extracts the changelog URL from GitHub releases."""

    name = "github.changelog_extractor"
    source = Source.pattern

    def extract(self, context, state):
        repo = self.get_client(context, state).get_repository()
        if repo.get('has_releases') and 'html_url' in repo:
            state.metadata_collector.collect("Pattern", 'https://discovery.biothings.io/ns/maSMP/changeLog', f"{repo['html_url']}/releases", 0.75)
        return super().extract(context, state)


class GitHubSoftwareRequirementExtractor(GitPlatformSoftwareRequirementExtractor, GitHubBaseExtractor):
    """Extracts software requirements from GitHub."""

    name = "github.software_requirements_extractor"


class GitHubLicenseCopyrightHolderExtractor(GitPlatformLicenseCopyrightHolderExtractor, GitHubBaseExtractor):
    """Extracts the license copyright holder from GitHub."""

    name = "github.extract_copyright_year_and_holder"


class GitHubStorageReqExtractor(GitPlatformStorageReqExtractor, GitHubBaseExtractor):
    """Extracts storage requirements from GitHub."""

    name = "github.storage_requirement_extractor"


class GitHubDownloadUrlExtractor(GitPlatformDownloadUrlExtractor, GitHubBaseExtractor):
    """Extracts download URLs from GitHub."""

    name = "github.GitHub_download_url_extractor"


class GitHubDeveloperDocumentationExtractor(GitPlatformDeveloperDocumentationExtractor, GitHubBaseExtractor):
    """Extracts developer documentation URLs from GitHub."""

    name = "github.developer_documentation_extractor"


class GitHubDocumentationExtractor(GitPlatformDocumentationPatternExtractor, GitHubBaseExtractor):
    """Extracts documentation URLs from GitHub."""

    name = "github.documentation_extractor"


class GitHubCodemetaExtractor(GitPlatformCodemetaExtractor, GitHubBaseExtractor):
    """Extracts codemeta metadata from GitHub."""

    name = "github.codemeta_extractor"


class GitHubConnossExtractor(GitPlatformConnossExtractor, GitHubBaseExtractor):
    """Extracts ConnOSS metadata from GitHub."""

    name = "github.connoss_extractor"

class GitHubNameCffExtractor(GitPlatformNameCffExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/name from GitHub (NameCffExtractor source)."""

    name = "github.name_cff_extractor"

class GitHubNameBibtexExtractor(GitPlatformNameBibtexExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/name from GitHub (NameBibtexExtractor source)."""

    name = "github.name_bibtex_extractor"

class GitHubDescriptionCffExtractor(GitPlatformDescriptionCffExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/description from GitHub (DescriptionCffExtractor source)."""

    name = "github.description_cff_extractor"

class GitHubUrlCffExtractor(GitPlatformUrlCffExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/url from GitHub (UrlCffExtractor source)."""

    name = "github.url_cff_extractor"

class GitHubAuthorOpenAlexExtractor(GitPlatformAuthorOpenAlexExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/author from GitHub (AuthorOpenAlexExtractor source)."""

    name = "github.author_open_alex_extractor"

class GitHubAuthorBibtexExtractor(GitPlatformAuthorBibtexExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/author from GitHub (AuthorBibtexExtractor source)."""

    name = "github.author_bibtex_extractor"

class GitHubLicenseCffExtractor(GitPlatformLicenseCffExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/license from GitHub (LicenseCffExtractor source)."""

    name = "github.license_cff_extractor"

class GitHubIdentifierReadmeExtractor(GitPlatformIdentifierReadmeExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/identifier from GitHub (IdentifierReadmeExtractor source)."""

    name = "github.identifier_readme_extractor"

class GitHubIdentifierBibtexExtractor(GitPlatformIdentifierBibtexExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/identifier from GitHub (IdentifierBibtexExtractor source)."""

    name = "github.identifier_bibtex_extractor"

class GitHubCitationBibtexExtractor(GitPlatformCitationBibtexExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/citation from GitHub (CitationBibtexExtractor source)."""

    name = "github.citation_bibtex_extractor"

class GitHubArchivedAtWaybackExtractor(GitPlatformArchivedAtWaybackExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/archivedAt from GitHub (ArchivedAtWaybackExtractor source)."""

    name = "github.archived_at_wayback_extractor"

class GitHubArchivedAtSoftwareHeritageExtractor(GitPlatformArchivedAtSoftwareHeritageExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/archivedAt from GitHub (ArchivedAtSoftwareHeritageExtractor source)."""

    name = "github.archived_at_software_heritage_extractor"

class GitHubContributorsFileExtractor(GitPlatformContributorsFileExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/contributor from GitHub (ContributorsFileExtractor source)."""

    name = "github.contributors_file_extractor"

class GitHubSoftwareVersionCffExtractor(GitPlatformSoftwareVersionCffExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/softwareVersion, https://schema.org/version from GitHub (SoftwareVersionCffExtractor source)."""

    name = "github.software_version_cff_extractor"

class GitHubDateCffExtractor(GitPlatformDateCffExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/datePublished from GitHub (DateCffExtractor source)."""

    name = "github.date_cff_extractor"

class GitHubDocumentationReadmeExtractor(GitPlatformDocumentationReadmeExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/documentation from GitHub (DocumentationReadmeExtractor source)."""

    name = "github.documentation_readme_extractor"

class GitHubDocumentationCffExtractor(GitPlatformDocumentationCffExtractor, GitHubBaseExtractor):
    """Extracts https://schema.org/documentation from GitHub (DocumentationCffExtractor source)."""

    name = "github.documentation_cff_extractor"