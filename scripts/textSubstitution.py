"""A text that a package changes wherever it appears."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from checkReport import CcheckReport
from forbiddenText import TEXT_SUFFIXES


@dataclass(frozen=True)
class CtextSubstitution:
    """Replaces every occurrence of a text in the text files of a package,
    such as the source of the campaign in its links, which recurs in many
    passages that are otherwise the same for every directory.

    The text must appear at least once in the package. When it no longer
    does, the build fails, so that a substitution that stopped doing anything
    is reviewed instead of being kept by mistake.
    """

    original: str
    replacement: str

    def applyIn(self, packageDir: Path, where: str, report: CcheckReport) -> None:
        """Replaces the text in every text file of packageDir and its
        subfolders. Line endings are read in any style and written as LF."""
        found = 0
        for file in sorted(path for path in packageDir.rglob("*") if path.is_file() and path.suffix in TEXT_SUFFIXES):
            text = file.read_text(encoding="utf-8")
            count = text.count(self.original)
            if count:
                found += count
                file.write_text(text.replace(self.original, self.replacement), encoding="utf-8", newline="\n")
        if found == 0:
            report.error(where, f"the text '{self.original}' appears nowhere in the package: update its substitution in scripts/packageVariants.py")
