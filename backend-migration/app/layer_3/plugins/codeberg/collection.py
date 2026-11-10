from app.layer_3.plugins.codeberg.codeberg_base_extractor import CodebergBaseExtractor
from app.layer_3.plugins.shared.sources import Source
from app.layer_3.plugins.shared.json_files.codemeta_json import GitPlatformCodemetaExtractor
from app.layer_3.plugins.shared.json_files.connoss_json import GitPlatformConnossExtractor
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
    GitPlatformDeveloperDocumentationExtractor,
    GitPlatformDocumentationPatternExtractor,
    GitPlatformDownloadUrlExtractor,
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


class CodebergNameExtractor(GitPlatformNameApiExtractor, CodebergBaseExtractor):
    """Extracts the repository name from Codeberg."""

    name = "codeberg.name_extractor"


class CodebergDescriptionExtractor(GitPlatformDescriptionApiExtractor, CodebergBaseExtractor):
    """Extracts the repository description from Codeberg."""

    name = "codeberg.description_extractor"


class CodebergUrlExtractor(GitPlatformUrlApiExtractor, CodebergBaseExtractor):
    """Extracts the repository URL from Codeberg."""

    name = "codeberg.url_extractor"


class CodebergCodeRepositoryExtractor(GitPlatformCodeRepositoryExtractor, CodebergBaseExtractor):
    """Extracts the code repository URL from Codeberg."""

    name = "codeberg.code_repository_extractor"


class CodebergProgrammingLanguageExtractor(GitPlatformProgrammingLanguageExtractor, CodebergBaseExtractor):
    """Extracts programming languages from Codeberg."""

    name = "codeberg.programming_language_extractor"


class CodebergAuthorExtractor(GitPlatformAuthorCffExtractor, CodebergBaseExtractor):
    """Extracts authors from CITATION.cff on Codeberg."""

    name = "codeberg.author_extractor"


class CodebergLicenseExtractor(GitPlatformLicenseFileExtractor, CodebergBaseExtractor):
    """Extracts the license from Codeberg."""

    name = "codeberg.license_extractor"



class CodebergIdentifierExtractor(GitPlatformIdentifierCffExtractor, CodebergBaseExtractor):
    """Extracts identifiers from CITATION.cff on Codeberg."""

    name = "codeberg.identifier_extractor"


class CodebergCitationExtractor(GitPlatformCitationCffExtractor, CodebergBaseExtractor):
    """Extracts citation metadata from CITATION.cff on Codeberg."""

    name = "codeberg.citation_extractor"


class CodebergKeywordsExtractor(GitPlatformKeywordsExtractor, CodebergBaseExtractor):
    """Extracts repository keywords from Codeberg."""

    name = "codeberg.keywords_extractor"


class CodebergReadmeExtractor(GitPlatformReadmeExtractor, CodebergBaseExtractor):
    """Extracts the README from Codeberg."""

    name = "codeberg.readme_extractor"


class CodebergVersionControlSystemExtractor(GitPlatformVersionControlSystemExtractor, CodebergBaseExtractor):
    """hardcoded, since Codeberg is a Git-only forge"""

    name = "codeberg.version_control_system_extractor"


class CodebergArchivedAtExtractor(GitPlatformArchivedAtReadmeExtractor, CodebergBaseExtractor):
    """Extracts archived-at metadata from Codeberg."""

    name = "codeberg.archived_at_extractor"


class CodebergContributorsExtractor(GitPlatformContributorsApiExtractor, CodebergBaseExtractor):
    """Extracts contributors from Codeberg."""

    name = "codeberg.contributors_extractor"


class CodebergReleaseNotesExtractor(CodebergBaseExtractor):
    """Extracts release notes from Codeberg releases."""

    name = "codeberg.release_notes_extractor"
    extracts = {'https://schema.org/releaseNotes', 'https://codemeta.github.io/terms/releaseNotes'}
    source = Source.platform_api

    def extract(self, context, state):
        releases = self.get_client(context, state).get_releases()
        if releases:
            release_url = releases[0]['html_url']
            state.metadata_collector.collect("Platform API", 'https://schema.org/releaseNotes', release_url, 0.95)
            state.metadata_collector.collect("Platform API", 'https://codemeta.github.io/terms/releaseNotes', release_url, 0.95)
        return state


class CodebergSoftwareVersionExtractor(GitPlatformSoftwareVersionApiExtractor, CodebergBaseExtractor):
    """Extracts the software version from Codeberg."""

    name = "codeberg.software_version_extractor"



class CodebergHasSourceCodeExtractor(GitPlatformHasSourceCodeExtractor, CodebergBaseExtractor):
    """Extracts source-code availability from Codeberg."""

    name = "codeberg.has_source_code_extractor"


class CodebergConditionsOfAccessExtractor(GitPlatformConditionsOfAccessExtractor, CodebergBaseExtractor):
    """Extracts conditions of access from Codeberg."""

    name = "codeberg.conditions_of_access_extractor"


class CodebergIsAccessibleForFreeExtractor(GitPlatformIsAccessibleForFreeExtractor, CodebergBaseExtractor):
    """Extracts free accessibility metadata from Codeberg."""

    name = "codeberg.is_accessible_for_free_extractor"


class CodebergDateExtractor(GitPlatformDateApiExtractor, CodebergBaseExtractor):
    """Extracts date metadata from Codeberg."""

    name = "codeberg.date_extractor"


class CodebergIssueTrackerExtractor(GitPlatformIssueTrackerExtractor, CodebergBaseExtractor):
    """Extracts the issue tracker URL from Codeberg."""

    name = "codeberg.issue_tracker_extractor"


class CodebergChangelogExtractor(GitPlatformChangelogExtractor, CodebergBaseExtractor):
    """Extracts the changelog URL from Codeberg releases."""

    name = "codeberg.changelog_extractor"
    source = Source.pattern

    def extract(self, context, state):
        repo = self.get_client(context, state).get_repository()
        if repo.get('has_releases') and 'html_url' in repo:
            state.metadata_collector.collect("Pattern", 'https://discovery.biothings.io/ns/maSMP/changeLog', f"{repo['html_url']}/releases", 0.75)
        return super().extract(context, state)


class CodebergSoftwareRequirementExtractor(GitPlatformSoftwareRequirementExtractor, CodebergBaseExtractor):
    """Extracts software requirements from Codeberg."""

    name = "codeberg.software_requirements_extractor"


class CodebergLicenseCopyrightHolderExtractor(GitPlatformLicenseCopyrightHolderExtractor, CodebergBaseExtractor):
    """Extracts the license copyright holder from Codeberg."""

    name = "codeberg.extract_copyright_year_and_holder"


class CodebergStorageReqExtractor(GitPlatformStorageReqExtractor, CodebergBaseExtractor):
    """Extracts storage requirements from Codeberg."""

    name = "codeberg.storage_requirement_extractor"


class CodebergDownloadUrlExtractor(GitPlatformDownloadUrlExtractor, CodebergBaseExtractor):
    """Extracts download URLs from Codeberg."""

    name = "codeberg.codeberg_download_url_extractor"


class CodebergDeveloperDocumentationExtractor(GitPlatformDeveloperDocumentationExtractor, CodebergBaseExtractor):
    """Extracts developer documentation URLs from Codeberg."""

    name = "codeberg.developer_documentation_extractor"


class CodebergDocumentationExtractor(GitPlatformDocumentationPatternExtractor, CodebergBaseExtractor):
    """Extracts documentation URLs from Codeberg."""

    name = "codeberg.documentation_extractor"


class CodebergCodemetaExtractor(GitPlatformCodemetaExtractor, CodebergBaseExtractor):
    """Extracts codemeta metadata from Codeberg."""

    name = "codeberg.codemeta_extractor"


class CodebergConnossExtractor(GitPlatformConnossExtractor, CodebergBaseExtractor):
    """Extracts ConnOSS metadata from Codeberg."""

    name = "codeberg.connoss_extractor"

class CodebergNameCffExtractor(GitPlatformNameCffExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/name from Codeberg (NameCffExtractor source)."""

    name = "codeberg.name_cff_extractor"

class CodebergNameBibtexExtractor(GitPlatformNameBibtexExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/name from Codeberg (NameBibtexExtractor source)."""

    name = "codeberg.name_bibtex_extractor"

class CodebergDescriptionCffExtractor(GitPlatformDescriptionCffExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/description from Codeberg (DescriptionCffExtractor source)."""

    name = "codeberg.description_cff_extractor"

class CodebergUrlCffExtractor(GitPlatformUrlCffExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/url from Codeberg (UrlCffExtractor source)."""

    name = "codeberg.url_cff_extractor"

class CodebergAuthorOpenAlexExtractor(GitPlatformAuthorOpenAlexExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/author from Codeberg (AuthorOpenAlexExtractor source)."""

    name = "codeberg.author_open_alex_extractor"

class CodebergAuthorBibtexExtractor(GitPlatformAuthorBibtexExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/author from Codeberg (AuthorBibtexExtractor source)."""

    name = "codeberg.author_bibtex_extractor"

class CodebergLicenseCffExtractor(GitPlatformLicenseCffExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/license from Codeberg (LicenseCffExtractor source)."""

    name = "codeberg.license_cff_extractor"

class CodebergIdentifierReadmeExtractor(GitPlatformIdentifierReadmeExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/identifier from Codeberg (IdentifierReadmeExtractor source)."""

    name = "codeberg.identifier_readme_extractor"

class CodebergIdentifierBibtexExtractor(GitPlatformIdentifierBibtexExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/identifier from Codeberg (IdentifierBibtexExtractor source)."""

    name = "codeberg.identifier_bibtex_extractor"

class CodebergCitationBibtexExtractor(GitPlatformCitationBibtexExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/citation from Codeberg (CitationBibtexExtractor source)."""

    name = "codeberg.citation_bibtex_extractor"

class CodebergArchivedAtWaybackExtractor(GitPlatformArchivedAtWaybackExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/archivedAt from Codeberg (ArchivedAtWaybackExtractor source)."""

    name = "codeberg.archived_at_wayback_extractor"

class CodebergArchivedAtSoftwareHeritageExtractor(GitPlatformArchivedAtSoftwareHeritageExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/archivedAt from Codeberg (ArchivedAtSoftwareHeritageExtractor source)."""

    name = "codeberg.archived_at_software_heritage_extractor"

class CodebergContributorsFileExtractor(GitPlatformContributorsFileExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/contributor from Codeberg (ContributorsFileExtractor source)."""

    name = "codeberg.contributors_file_extractor"

class CodebergSoftwareVersionCffExtractor(GitPlatformSoftwareVersionCffExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/softwareVersion, https://schema.org/version from Codeberg (SoftwareVersionCffExtractor source)."""

    name = "codeberg.software_version_cff_extractor"

class CodebergDateCffExtractor(GitPlatformDateCffExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/datePublished from Codeberg (DateCffExtractor source)."""

    name = "codeberg.date_cff_extractor"

class CodebergDocumentationReadmeExtractor(GitPlatformDocumentationReadmeExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/documentation from Codeberg (DocumentationReadmeExtractor source)."""

    name = "codeberg.documentation_readme_extractor"

class CodebergDocumentationCffExtractor(GitPlatformDocumentationCffExtractor, CodebergBaseExtractor):
    """Extracts https://schema.org/documentation from Codeberg (DocumentationCffExtractor source)."""

    name = "codeberg.documentation_cff_extractor"