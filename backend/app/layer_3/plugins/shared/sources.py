try:
    from enum import StrEnum
except ImportError:  # Python 3.10 and earlier
    from enum import Enum

    class StrEnum(str, Enum):
        """Stand-in for enum.StrEnum, which was added in Python 3.11."""

        def __str__(self) -> str:
            return str(self.value)


class Source(StrEnum):
    bibtex = "BibTeX"
    cff_file = "CFF File"
    changelog_file = "Changelog File"
    codemeta_json = "Codemeta JSON"
    connoss_file = "Connoss JSON"
    constant = "Constant"
    contributors_file = "Contributors File"
    license_file = "License File"
    llm_readme = "LLM README"
    open_alex = "OpenAlex"
    pattern = "Pattern"
    platform_api = "Platform API"
    readme = "README"
    software_heritage = "Software Heritage"
    wayback_machine = "Wayback Machine"