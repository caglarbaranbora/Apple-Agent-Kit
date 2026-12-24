import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import validate_artifact  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT_PATH = REPO_ROOT / "scripts" / "validate_artifact.py"


VALID_KNOWLEDGE = """# Example

## Metadata

```yaml
id: knowledge.style-guide.example
artifact_type: knowledge
title: Example
version: 0.1.0
status: Draft
owner: Apple Agent Kit
summary: An example contract.
domain: Style Guide
tags:
  - example
depends_on: []
related: []
references:
  - https://developer.apple.com/design/human-interface-guidelines/inclusion
last_updated: 2026-08-07
```

## Intent

Example intent.

## Rules

### Rule 1

Example rule.

## Compliant Example

OK.

## Non-Compliant Example

Not OK.

## Dependencies

None.
"""


VALID_ADR = """# ADR-0001: Example Domain Scope

## Metadata

```yaml
id: adr.0001
artifact_type: adr
title: Example Domain Scope
version: 1.0.0
status: Approved
domain: Example
related: []
last_updated: 2026-09-10
```

## Context

Why the Example domain's scope was set where it was.

## Decision

Example domain covers X, Y, Z.

## Consequences

Affects `knowledge/example/`.

## Verification Log

- 2026-09-10: initial scope recorded.
"""


class TestValidateKnowledge(unittest.TestCase):
    def test_valid_contract_has_no_errors(self):
        errors = validate_artifact.validate_text(VALID_KNOWLEDGE, "knowledge")
        self.assertEqual(errors, [])

    def test_line_cap_exceeded(self):
        text = VALID_KNOWLEDGE + ("\nextra line\n" * 150)
        errors = validate_artifact.validate_text(text, "knowledge")
        self.assertTrue(any("line cap" in e for e in errors))

    def test_missing_required_section(self):
        text = VALID_KNOWLEDGE.replace("## Rules", "## Renamed")
        errors = validate_artifact.validate_text(text, "knowledge")
        self.assertTrue(any("## Rules" in e for e in errors))

    def test_missing_metadata_field(self):
        text = VALID_KNOWLEDGE.replace("domain: Style Guide\n", "")
        errors = validate_artifact.validate_text(text, "knowledge")
        self.assertTrue(any("domain" in e for e in errors))

    def test_space_before_yaml_fence_is_accepted(self):
        # Repo convention (see knowledge/authentication/sign-in-terminology.md
        # and templates/knowledge-contract.md) is "``` yaml" with a space.
        text = VALID_KNOWLEDGE.replace("```yaml", "``` yaml")
        errors = validate_artifact.validate_text(text, "knowledge")
        metadata_errors = [e for e in errors if "metadata" in e]
        self.assertEqual(metadata_errors, [])

    def test_substring_heading_match_is_rejected(self):
        # A heading that merely *contains* "## Rules" as a substring (e.g. a
        # renamed "## Rules of Thumb") must NOT satisfy the "## Rules"
        # requirement -- only an exact standalone heading line should.
        text = VALID_KNOWLEDGE.replace("## Rules", "## Rules of Thumb")
        errors = validate_artifact.validate_text(text, "knowledge")
        self.assertTrue(
            any(e == "missing required section: ## Rules" for e in errors),
            f"expected a missing '## Rules' error, got: {errors}",
        )

    def test_missing_metadata_yaml_block_entirely(self):
        # No ```yaml fence anywhere in the document (not just an empty one).
        text = re.sub(r"```\s*ya?ml\n.*?```\n", "", VALID_KNOWLEDGE, flags=re.DOTALL)
        self.assertNotIn("```", text)
        errors = validate_artifact.validate_text(text, "knowledge")
        self.assertIn("missing metadata YAML block", errors)

    def test_old_metadata_dialect_is_rejected(self):
        # `type:` and `updated:` were the pre-v1 field names. The repository now
        # has one dialect; the old names must not satisfy the new requirement.
        text = VALID_KNOWLEDGE.replace(
            "artifact_type: knowledge", "type: knowledge"
        ).replace("last_updated: 2026-08-07", "updated: 2026-08-07")
        errors = validate_artifact.validate_text(text, "knowledge")
        self.assertTrue(any("artifact_type" in e for e in errors))
        self.assertTrue(any("last_updated" in e for e in errors))

    def test_dependencies_section_is_required(self):
        # Transitive resolution lives in the Knowledge layer, so every Contract
        # must declare its dependencies -- see docs/architecture/routing-model.md.
        text = VALID_KNOWLEDGE.replace("## Dependencies", "## Deps")
        errors = validate_artifact.validate_text(text, "knowledge")
        self.assertIn("missing required section: ## Dependencies", errors)


class TestValidateAdr(unittest.TestCase):
    def test_valid_adr_has_no_errors(self):
        errors = validate_artifact.validate_text(VALID_ADR, "adr")
        self.assertEqual(errors, [])

    def test_line_cap_is_150(self):
        text = VALID_ADR + ("\nextra line\n" * 150)
        errors = validate_artifact.validate_text(text, "adr")
        self.assertTrue(any("line cap" in e for e in errors))
        self.assertTrue(any("> 150" in e for e in errors))

    def test_missing_context_section_is_rejected(self):
        text = VALID_ADR.replace("## Context", "## Renamed")
        errors = validate_artifact.validate_text(text, "adr")
        self.assertIn("missing required section: ## Context", errors)

    def test_missing_verification_log_section_is_rejected(self):
        text = VALID_ADR.replace("## Verification Log", "## Renamed")
        errors = validate_artifact.validate_text(text, "adr")
        self.assertIn("missing required section: ## Verification Log", errors)

    def test_missing_domain_field_is_rejected(self):
        text = VALID_ADR.replace("domain: Example\n", "")
        errors = validate_artifact.validate_text(text, "adr")
        self.assertTrue(any("domain" in e for e in errors))

    def test_adr_under_docs_adr_is_accepted(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "docs" / "adr" / "0001-example-scope.md"
            path.parent.mkdir(parents=True)
            path.write_text(VALID_ADR)
            errors = validate_artifact.validate_file(path, "adr")
        self.assertEqual(errors, [])

    def test_adr_under_knowledge_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "knowledge" / "example" / "misfiled.md"
            path.parent.mkdir(parents=True)
            path.write_text(VALID_ADR)
            errors = validate_artifact.validate_file(path, "adr")
        self.assertTrue(any("belongs under `docs/adr/`" in e for e in errors), errors)


VALID_SKILL = """---
name: example
description: Example skill description. Use when the task involves example things. Triggers on example, sample, demo.
id: skill.style-guide.example
title: Example Skill
version: 0.1.0
status: Draft
artifact_type: skill
domain: Style Guide
routes:
  - example
related:
  - knowledge.style-guide.example
last_updated: 2026-07-30
---

# Example Skill

## Purpose

Example purpose.

## Routing

Example routing.

## Stop Conditions

Example stop conditions.
"""

OLD_FORMAT_SKILL = """# Example Skill

## Metadata

```yaml
id: skill.style-guide.example
title: Example Skill
version: 0.1.0
status: Draft
artifact_type: skill
domain: Style Guide
routes:
  - example
related:
  - knowledge.style-guide.example
last_updated: 2026-07-30
```

## Purpose

Example purpose.

## Triggers

Example triggers.

## Routing

Example routing.

## Stop Conditions

Example stop conditions.
"""


class TestValidateSkill(unittest.TestCase):
    def test_valid_skill_has_no_errors(self):
        errors = validate_artifact.validate_text(VALID_SKILL, "skill")
        self.assertEqual(errors, [])

    def test_missing_name_field(self):
        text = VALID_SKILL.replace("name: example\n", "")
        errors = validate_artifact.validate_text(text, "skill")
        self.assertTrue(any("name" in e for e in errors))

    def test_missing_description_field(self):
        text = VALID_SKILL.replace(
            "description: Example skill description. Use when the task involves example things. Triggers on example, sample, demo.\n",
            "",
        )
        errors = validate_artifact.validate_text(text, "skill")
        self.assertTrue(any("description" in e for e in errors))

    def test_old_fenced_metadata_format_is_rejected(self):
        # Real Claude Code skill discovery requires frontmatter at byte
        # offset 0. A fenced ```yaml block under a "## Metadata" heading
        # (the old repo convention) must no longer satisfy a skill artifact,
        # even though it still satisfies knowledge/reference artifacts.
        errors = validate_artifact.validate_text(OLD_FORMAT_SKILL, "skill")
        self.assertIn("missing metadata YAML block", errors)

    def test_triggers_section_not_required(self):
        # VALID_SKILL has no "## Triggers" section and must still pass --
        # trigger content now lives in the frontmatter `description`.
        self.assertNotIn("## Triggers", VALID_SKILL)
        errors = validate_artifact.validate_text(VALID_SKILL, "skill")
        self.assertEqual(errors, [])

    def test_line_cap_is_80(self):
        text = VALID_SKILL + ("\nextra line\n" * 70)
        errors = validate_artifact.validate_text(text, "skill")
        self.assertTrue(any("line cap" in e for e in errors))

    def test_line_cap_not_exceeded_at_79_lines(self):
        line_count = len(VALID_SKILL.splitlines())
        padding = 79 - line_count
        self.assertGreater(padding, 0)
        text = VALID_SKILL + ("\nx\n" * (padding // 2))
        errors = validate_artifact.validate_text(text, "skill")
        self.assertFalse(any("line cap" in e for e in errors))

    DESCRIPTION = (
        "description: Example skill description. Use when the task involves "
        "example things. Triggers on example, sample, demo.\n"
    )

    def errors_for_description(self, value):
        self.assertIn(self.DESCRIPTION, VALID_SKILL)
        text = VALID_SKILL.replace(self.DESCRIPTION, f"description: {value}\n")
        return validate_artifact.validate_text(text, "skill")

    def test_unquoted_hash_in_description_is_rejected(self):
        # YAML starts a comment at ` #`, so everything after it is dropped
        # silently: tipkit shipped 283 of its 1,103 characters this way.
        errors = self.errors_for_description("Use when writing #Rule(_:) macros.")
        self.assertTrue(any("comment" in e for e in errors), errors)

    def test_unquoted_colon_space_in_description_is_rejected(self):
        errors = self.errors_for_description("Use when writing class Foo: XCTestCase.")
        self.assertTrue(any("not valid YAML" in e for e in errors), errors)

    def test_quoted_description_may_hold_hash_and_colon(self):
        for quote in ("'", '"'):
            value = f"{quote}Use when writing class Foo: Bar or #Rule.{quote}"
            self.assertEqual(self.errors_for_description(value), [])

    def test_hash_and_colon_without_the_space_are_accepted(self):
        self.assertEqual(self.errors_for_description("Use for map(_:) and C#."), [])

    def test_description_cap_is_220(self):
        self.assertEqual(self.errors_for_description("x" * 220), [])
        errors = self.errors_for_description("x" * 221)
        self.assertTrue(any("221 > 220" in e for e in errors), errors)

    def test_quotes_do_not_count_towards_the_cap(self):
        self.assertEqual(self.errors_for_description('"' + "x" * 220 + '"'), [])

    def test_every_skill_path_line_resolves(self):
        # The agent resolves paths from the Skill's own directory, in a session
        # whose working directory is somebody else's project.
        for path in sorted(REPO_ROOT.glob("skills/*/SKILL.md")):
            text = path.read_text()
            if "artifact_type: entry" in text:
                continue
            match = re.search(r"All paths relative to\s+`?([^\s`]+/)", text)
            self.assertIsNotNone(match, path)
            self.assertTrue((path.parent / match.group(1)).is_dir(), path)


VALID_REFERENCE = """# Example Domain

Status: Draft
Version: 0.1.0

## Metadata

``` yaml
id: reference.apple.example-domain
artifact_type: reference
title: Example Domain
version: 0.1.0
status: Draft
owner: Apple Agent Kit
summary: Reference index for Apple's example documentation.
domain: Example Domain
last_updated: 2026-08-07
```

## Source

https://developer.apple.com/documentation/example

## Purpose

Reference index for Apple's example documentation.

## Primary Topics

- Example topic

## Used By

- [[knowledge/example-domain/example]]
"""


class TestValidateReference(unittest.TestCase):
    def test_valid_reference_has_no_errors(self):
        errors = validate_artifact.validate_text(VALID_REFERENCE, "reference")
        self.assertEqual(errors, [])

    def test_reference_requires_its_sections(self):
        # Before v1 finalization a Reference had no specification at all, so an
        # empty file passed. All four sections are now required.
        for heading in ("## Source", "## Purpose", "## Primary Topics", "## Used By"):
            text = VALID_REFERENCE.replace(heading, heading + " Renamed")
            errors = validate_artifact.validate_text(text, "reference")
            self.assertIn(f"missing required section: {heading}", errors)

    def test_reference_requires_base_metadata(self):
        text = VALID_REFERENCE.replace("artifact_type: reference\n", "")
        errors = validate_artifact.validate_text(text, "reference")
        self.assertTrue(any("artifact_type" in e for e in errors))

    def test_reference_line_cap_is_98(self):
        text = VALID_REFERENCE + ("\nextra line\n" * 60)
        errors = validate_artifact.validate_text(text, "reference")
        self.assertTrue(any("line cap" in e for e in errors))
        self.assertTrue(any("> 98" in e for e in errors))

    def test_empty_reference_no_longer_passes(self):
        errors = validate_artifact.validate_text("# Empty\n", "reference")
        self.assertIn("missing metadata YAML block", errors)
        self.assertTrue(any("missing required section" in e for e in errors))


class TestMetadataSchema(unittest.TestCase):
    def test_base_fields_required_of_every_type(self):
        for artifact_type in validate_artifact.ARTIFACT_TYPES:
            fields = validate_artifact.required_metadata_fields(artifact_type)
            for base in validate_artifact.BASE_METADATA_FIELDS:
                self.assertIn(base, fields, f"{artifact_type} is missing {base}")

    def test_workflow_and_entry_are_not_domain_scoped(self):
        # A workflow spans domains by definition; the entry point belongs to
        # none. Both are why `domain` is an extension, not a base field.
        self.assertNotIn("domain", validate_artifact.required_metadata_fields("workflow"))
        self.assertNotIn("domain", validate_artifact.required_metadata_fields("entry"))
        self.assertIn("domain", validate_artifact.required_metadata_fields("knowledge"))


class TestEnumsAndVersion(unittest.TestCase):
    def test_unknown_status_is_rejected(self):
        # docs/artifact-lifecycle.md names four states. "Review" was dropped.
        text = VALID_KNOWLEDGE.replace("status: Draft", "status: Review")
        errors = validate_artifact.validate_text(text, "knowledge")
        self.assertTrue(any("unknown status" in e for e in errors), errors)

    def test_every_lifecycle_state_is_accepted(self):
        # Every state on a version that state permits. `Draft` may sit on 0.x;
        # the three post-approval states may not, so the fixture is versioned
        # per status rather than the check being loosened to accommodate it.
        for status in validate_artifact.STATUSES:
            version = "0.1.0" if status == "Draft" else "1.0.0"
            text = VALID_KNOWLEDGE.replace(
                "status: Draft", f"status: {status}"
            ).replace("version: 0.1.0", f"version: {version}")
            errors = validate_artifact.validate_text(text, "knowledge")
            self.assertEqual(errors, [], f"{status} was rejected")

    def test_prose_header_disagreeing_on_status_is_rejected(self):
        # The header duplicates two metadata fields. Nothing compared them
        # before Phase 6, and the promotion pass writes both.
        text = VALID_REFERENCE.replace("status: Draft", "status: Approved").replace(
            "version: 0.1.0", "version: 1.0.0"
        )
        errors = validate_artifact.validate_text(text, "reference")
        self.assertTrue(any("prose header says `Status:" in e for e in errors), errors)

    def test_prose_header_disagreeing_on_version_is_rejected(self):
        text = VALID_REFERENCE.replace("version: 0.1.0", "version: 0.2.0")
        errors = validate_artifact.validate_text(text, "reference")
        self.assertTrue(any("prose header says `Version:" in e for e in errors), errors)

    def test_prose_header_agreeing_is_accepted(self):
        text = (
            VALID_REFERENCE.replace("Status: Draft", "Status: Approved")
            .replace("status: Draft", "status: Approved")
            .replace("Version: 0.1.0", "Version: 1.0.0")
            .replace("version: 0.1.0", "version: 1.0.0")
        )
        self.assertEqual(validate_artifact.validate_text(text, "reference"), [])

    def test_an_artifact_without_a_prose_header_is_not_penalized(self):
        # Skills carry frontmatter and no header. Absence is the convention,
        # not an omission.
        self.assertNotIn("Status:", VALID_KNOWLEDGE)
        self.assertEqual(
            validate_artifact.validate_text(VALID_KNOWLEDGE, "knowledge"), []
        )

    def test_approved_on_a_zero_version_is_rejected(self):
        # artifact-lifecycle.md, "Versioning": approval establishes 1.0.0.
        text = VALID_KNOWLEDGE.replace("status: Draft", "status: Approved")
        errors = validate_artifact.validate_text(text, "knowledge")
        self.assertTrue(any("stable version" in e for e in errors), errors)

    def test_approved_on_one_zero_zero_is_accepted(self):
        text = VALID_KNOWLEDGE.replace("status: Draft", "status: Approved").replace(
            "version: 0.1.0", "version: 1.0.0"
        )
        self.assertEqual(validate_artifact.validate_text(text, "knowledge"), [])

    def test_draft_on_a_zero_version_is_accepted(self):
        # The floor applies to Approved only. Draft is where 0.x belongs.
        self.assertEqual(
            validate_artifact.validate_text(VALID_KNOWLEDGE, "knowledge"), []
        )

    def test_non_semantic_version_is_rejected(self):
        for bad in ("1.0", "v1.0.0", "1.0.0-beta", "latest"):
            text = VALID_KNOWLEDGE.replace("version: 0.1.0", f"version: {bad}")
            errors = validate_artifact.validate_text(text, "knowledge")
            self.assertTrue(
                any("semantic version" in e for e in errors), f"{bad} was accepted"
            )

    def test_artifact_type_must_match_the_type_being_validated(self):
        # A Reference validated as knowledge must fail on the field, not merely
        # on its sections -- the two are different failures.
        errors = validate_artifact.validate_text(VALID_REFERENCE, "knowledge")
        self.assertTrue(
            any("artifact_type is `reference`" in e for e in errors), errors
        )


class TestLocationAgreement(unittest.TestCase):
    def test_knowledge_under_references_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "references" / "apple" / "misfiled.md"
            path.parent.mkdir(parents=True)
            path.write_text(VALID_KNOWLEDGE)
            errors = validate_artifact.validate_file(path, "knowledge")
        self.assertTrue(any("belongs under `knowledge/`" in e for e in errors), errors)

    def test_knowledge_under_knowledge_is_accepted(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "knowledge" / "style-guide" / "example.md"
            path.parent.mkdir(parents=True)
            path.write_text(VALID_KNOWLEDGE)
            errors = validate_artifact.validate_file(path, "knowledge")
        self.assertEqual(errors, [])

    def test_a_file_outside_the_artifact_tree_is_not_misfiled(self):
        # A fixture in a scratch directory is in no artifact root at all, which
        # is not the same thing as being in the wrong one.
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "example.md"
            path.write_text(VALID_KNOWLEDGE)
            errors = validate_artifact.validate_file(path, "knowledge")
        self.assertEqual(errors, [])


class TestValidateAll(unittest.TestCase):
    def _build(self, tmpdir):
        root = Path(tmpdir)
        (root / "knowledge" / "style-guide").mkdir(parents=True)
        (root / "knowledge" / "style-guide" / "example.md").write_text(VALID_KNOWLEDGE)
        (root / "skills" / "style-guide").mkdir(parents=True)
        (root / "skills" / "style-guide" / "SKILL.md").write_text(VALID_SKILL)
        return root

    def test_type_is_taken_from_metadata_not_from_location(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = self._build(tmpdir)
            checked, failures = validate_artifact.validate_all(root)
        self.assertEqual(checked, 2)
        self.assertEqual(failures, {})

    def test_an_entry_among_the_skills_is_validated_as_an_entry(self):
        # skills/apple-agent-kit/SKILL.md is the entry point, not a Skill. Only
        # its metadata says so, and --all must believe the metadata.
        entry = (
            "---\nname: apple-agent-kit\ndescription: Entry point.\n"
            "id: entry.apple-agent-kit\nartifact_type: entry\n"
            "title: Apple Agent Kit\nversion: 1.0.0\nstatus: Approved\n"
            "last_updated: 2026-08-07\n---\n\nRead AGENTS.md.\n"
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            root = self._build(tmpdir)
            (root / "skills" / "apple-agent-kit").mkdir()
            (root / "skills" / "apple-agent-kit" / "SKILL.md").write_text(entry)
            checked, failures = validate_artifact.validate_all(root)
        self.assertEqual(checked, 3)
        self.assertEqual(failures, {})

    def test_a_broken_artifact_is_reported_with_its_path(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            root = self._build(tmpdir)
            broken = root / "knowledge" / "style-guide" / "example.md"
            broken.write_text(VALID_KNOWLEDGE.replace("## Rules", "## Guidelines"))
            checked, failures = validate_artifact.validate_all(root)
        self.assertIn(broken, failures)
        self.assertIn("missing required section: ## Rules", failures[broken])


class TestValidateArtifactCLI(unittest.TestCase):
    def _run_cli(self, path, artifact_type):
        return subprocess.run(
            [sys.executable, str(SCRIPT_PATH), str(path), "--type", artifact_type],
            capture_output=True,
            text=True,
        )

    def test_cli_pass_exit_code_and_output(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "valid.md"
            path.write_text(VALID_KNOWLEDGE)
            result = self._run_cli(path, "knowledge")
        self.assertEqual(result.returncode, 0)
        self.assertIn("PASS:", result.stdout)
        self.assertNotIn("FAIL:", result.stdout)

    def test_cli_fail_exit_code_and_output(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "invalid.md"
            path.write_text(VALID_KNOWLEDGE.replace("## Rules", "## Rules of Thumb"))
            result = self._run_cli(path, "knowledge")
        self.assertEqual(result.returncode, 1)
        self.assertIn("FAIL:", result.stdout)
        self.assertIn("## Rules", result.stdout)


if __name__ == "__main__":
    unittest.main()
