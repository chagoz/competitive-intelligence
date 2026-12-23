"""C1: a story whose Evidence Registry step count is more than the Signal history rows (archive included)
that carry its name gets a TO LINK line; as many rows or more (several rows of one happening, one step) pass.

Run: python3 -I -B tests/tickets/stories-counts-match/test_C1.py <pr_root>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harness as h  # noqa: E402

LABELS = "Label checks without asking suppliers"
NATIONAL = "Claims checked against national rules"
VAULTS = "Evidence vaults for agencies"


def inkhaus_rows():
    """Three rows whose Story cell is exactly LABELS, one whose cell only starts like it, one of another story,
    one with no story."""
    return [
        h.row("2026-11-26", LABELS, "Shipped label checks"),
        h.row("2026-11-03", "Label checks", "Showed a label scanner"),
        h.row("2026-10-14", VAULTS, "Opened a proof vault"),
        h.row("2026-09-22", LABELS, "Demoed label checks in a webinar"),
        h.row("2026-09-02", "", "Hired a product lead"),
        h.row("2026-08-19", LABELS, "Wrote about supplier fatigue"),
    ]


def agree(root, scratch):
    """Counts agree: inkhaus 3 rows and Steps 3; a Story: row for a company with no profile is not judged."""
    files = {
        "profiles/inkhaus.md": h.new_profile("inkhaus", "Inkhaus", inkhaus_rows()),
        "evidence-registry.csv": (h.story_row("inkhaus", LABELS, 3, "2026-08", "2026-11-26")
                                  + h.story_row("labeltrust", LABELS, 2, "2026-10", "2026-11-20")),
        f"stories/{h.slug(LABELS)}.md": h.story_record(LABELS, ["inkhaus", "labeltrust"], 5, "2026-08", "2026-11-26"),
    }
    code, out = h.check_data(root, h.data_folder(scratch, files))
    return h.no_link_errors("counts agree (inkhaus 3 rows, Steps 3; labeltrust has no profile)", code, out,
                              [(LABELS, "inkhaus"), (LABELS, "labeltrust")])


def new_form_fewer(root, scratch):
    """New-form profile with fewer linked rows than its Steps: 3 rows, Steps 5."""
    files = {
        "profiles/inkhaus.md": h.new_profile("inkhaus", "Inkhaus", inkhaus_rows()),
        "evidence-registry.csv": h.story_row("inkhaus", LABELS, 5, "2026-08", "2026-11-26"),
        f"stories/{h.slug(LABELS)}.md": h.story_record(LABELS, ["inkhaus"], 5, "2026-08", "2026-11-26"),
    }
    code, out = h.check_data(root, h.data_folder(scratch, files))
    return h.to_link_errors("new-form profile, 3 linked rows, Steps 5", code, out, LABELS, "inkhaus", 5, 3)


def old_form(root, scratch):
    """Old-form profile with no Story column counts 0: Steps 8 claims more."""
    files = {
        "profiles/claimwise.md": h.old_profile("claimwise", "Claimwise"),
        "evidence-registry.csv": h.story_row("claimwise", NATIONAL, 8, "2026-06", "2026-11-25"),
        f"stories/{h.slug(NATIONAL)}.md": h.story_record(NATIONAL, ["claimwise"], 8, "2026-06", "2026-11-25"),
    }
    code, out = h.check_data(root, h.data_folder(scratch, files))
    return h.to_link_errors("old-form profile with no Story column, Steps 8", code, out, NATIONAL, "claimwise", 8, 0)


def archived(root, scratch, steps):
    """Two linked rows on the live profile, three in archive/profiles/sorrel.md (one more of another story)."""
    live = [
        h.row("2026-12-08", VAULTS, "Opened the vault to agencies"),
        h.row("2026-11-12", "", "Bought a label team"),
        h.row("2026-10-30", VAULTS, "Added proof files per claim"),
    ]
    old = [
        h.row("2026-04-14", VAULTS, "Demoed the vault at a partner day"),
        h.row("2026-03-03", LABELS, "Announced label scans"),
        h.row("2026-02-10", VAULTS, "Announced agency seats"),
        h.row("2026-01-20", VAULTS, "Wrote about agency proof"),
    ]
    note = "*Before 2026-06-01: 4 signals in archive/profiles/sorrel.md.*"
    files = {
        "profiles/sorrel.md": h.new_profile("sorrel", "Sorrel", live, note),
        "archive/profiles/sorrel.md": h.archive_profile("Sorrel", old),
        "evidence-registry.csv": h.story_row("sorrel", VAULTS, steps, "2026-01", "2026-12-08"),
        f"stories/{h.slug(VAULTS)}.md": h.story_record(VAULTS, ["sorrel"], steps, "2026-01", "2026-12-08"),
    }
    return h.check_data(root, h.data_folder(scratch, files))


def other_case(root, scratch):
    """The registry writes the company id as Inkhaus, the file is profiles/inkhaus.md: still judged.
    3 rows, Steps 4."""
    files = {
        "profiles/inkhaus.md": h.new_profile("inkhaus", "Inkhaus", inkhaus_rows()),
        "evidence-registry.csv": h.story_row("Inkhaus", LABELS, 4, "2026-08", "2026-11-26"),
        f"stories/{h.slug(LABELS)}.md": h.story_record(LABELS, ["Inkhaus"], 4, "2026-08", "2026-11-26"),
    }
    code, out = h.check_data(root, h.data_folder(scratch, files))
    return h.to_link_errors("company id Inkhaus in the registry, profiles/inkhaus.md, 3 linked rows, Steps 4",
                            code, out, LABELS, "inkhaus", 4, 3)


def run(root, scratch):
    errs = []
    errs += agree(root, scratch)
    errs += new_form_fewer(root, scratch)
    errs += old_form(root, scratch)
    errs += other_case(root, scratch)
    code, out = archived(root, scratch, 5)
    errs += h.no_link_errors("archived rows count (sorrel 2 live + 3 archived rows, Steps 5)", code, out,
                             [(VAULTS, "sorrel")])
    code, out = archived(root, scratch, 2)
    errs += h.no_link_errors("more rows than steps (sorrel 2 live + 3 archived rows, several of one happening, "
                             "Steps 2)", code, out, [(VAULTS, "sorrel")])
    return errs


if __name__ == "__main__":
    h.main(run)
