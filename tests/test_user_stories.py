"""KGS-658: requirements carry a milestone, stories carry points, and acceptance is recorded, not claimed.

Each test runs the real commands in a freshly generated project, with a small
script standing in for the agent.
"""
import json
import re
import sys

import pytest

from filled_spec import filled_spec
from test_records_tell_the_truth import FINISH, ROOT, RUNS, generated, project, said  # noqa: F401

STORIES = "docs/product/user_stories.md"
SPEC = "orchestration/system_spec.md"
BUILT = "docs/verification/TASK-901/run.md"
CHECKED = "docs/verification/TASK-902/acceptance.md"
STORY = """# User stories

### US-001: Save a note
**Requirement**: REQ-001
**Story Points**: 3
**User Story**: As an operator, I want to save a note.
**Acceptance Criteria**:
- AC1: Given a note, when I save it, then it is stored.
- AC2: Given an empty note, when I save it, then it is refused.
"""
ACCEPTED = """## Story acceptance: US-001
- Tests: Passed (18 passed, 0 failed)
- AC1: Confirmed
- AC2: Confirmed
"""
BUILD = {"Task ID": "TASK-901", "Owner Agent": "Backend Developer", "Requires Authority": "implementation",
         "Evidence Required": f"`{BUILT}`", "Story ID": "US-001"}
CHECK = {"Task ID": "TASK-902", "Owner Agent": "QA Engineer", "Dependencies": "TASK-901",
         "Evidence Required": f"`{CHECKED}`", "Story ID": "US-001"}


def finish(task, path, text="synthetic\n", more=""):
    return FINISH + f"write({path!r}, {text!r}); {more}\nstatus({task!r}, 'Done')\n"


BUILD_DONE = finish("TASK-901", BUILT)


@pytest.fixture
def building(project):  # noqa: F811
    """A project past Gate 1, with one story, its build task and its QA task."""
    said(project.approve_gate("--authorize", "implementation"), 0)
    project.write(SPEC, filled_spec())
    project.write(STORIES, STORY)
    project.board(BUILD, CHECK)
    return project


# ---- target milestones ------------------------------------------------------

def locked(project, spec):
    project.write(SPEC, spec)
    return project.tool("validate_spec", "--mode", "locked", SPEC)


def test_a_spec_whose_requirements_have_milestones_can_be_locked(project):
    said(locked(project, filled_spec()), 0)


@pytest.mark.parametrize("row, problem", [
    ("| REQ-001 | Save notes | |", "REQ-001 has no Target Milestone"),
    ("| REQ-001 | Save notes | None |", "REQ-001 has no Target Milestone"),
    ("| REQ-001 | Save notes | Not recorded |", "REQ-001 has no Target Milestone"),
    ("| REQ-001 | Save notes |", "REQ-001 has no Target Milestone"),
    ("| REQ-001 | Save notes | To be determined |", "REQ-001 has no Target Milestone"),
    ("| REQ-001 | Save notes | Later |", "REQ-001 has no Target Milestone"),
    ("| REQ-001 | Save or find | notes | v1.0 |", "REQ-001 has more cells than the table has columns"),
    ("| REQ-001 | Save notes | v1.0 |\n\n- REQ-002: Find notes", "'- REQ-002: Find notes' is not a row"),
    ("| REQ-001 | Save notes | v1.0 |\nREQ-002 | Find notes | v1.0", "'REQ-002 | Find notes | v1.0' is not a row"),
    ("| REQ-001 | | v1.0 |", "REQ-001 has no Requirement"),
    ("| R1 | Save notes | v1.0 |", "'R1' must look like REQ-001"),
    ("| REQ-001 | Save notes | v1.0 |\n| REQ-001 | Find notes | v1.0 |", "REQ-001 is listed more than once"),
    ("", "Requirements lists no requirement"),
    *((f"| REQ-001 | Save notes | {undecided} |", "REQ-001") for undecided in ("To be scheduled", "Later, when funded")),
])
def test_a_requirement_without_a_milestone_stops_the_lock(project, row, problem):
    spec = re.sub(r"^\| REQ-001 .*\n", row + "\n" if row else "", filled_spec(), flags=re.M)
    said(locked(project, spec), 1, problem)


@pytest.mark.parametrize("milestone", ["To be released in v2.0", "Later in 2027 (Q3)"])
def test_a_milestone_may_be_put_in_words(project, milestone):
    spec = re.sub(r"^\| REQ-001 .*", f"| REQ-001 | Save notes | {milestone} |\n\nREQ-001 comes from the contract.",
                  filled_spec(), flags=re.M)
    said(locked(project, spec), 0)


def test_the_milestone_is_found_by_its_column_name(project):
    def spec(header, row):
        text = re.sub(r"^\| REQ-001 .*", row, filled_spec(), flags=re.M)
        return text.replace("| ID | Requirement | Target Milestone |", header)
    wide = "| ID | Requirement | Priority | Target Milestone |"
    said(locked(project, spec(wide, "| REQ-001 | Save notes | High | |")), 1, "REQ-001 has no Target Milestone")
    said(locked(project, spec(wide, "| REQ-001 | Save notes | High | v1.0 |")), 0)
    said(locked(project, spec("| ID | Requirement | Priority |", "| REQ-001 | Save notes | High |")), 1,
         "needs the columns ID, Requirement and Target Milestone")


def test_removing_the_requirements_table_does_not_avoid_the_check(project):
    spec = re.sub(r"### Requirements\n.*?(?=\n### )", "", filled_spec(), flags=re.S)
    template = project.root / "orchestration/system-spec-template.md"
    template.write_text(re.sub(r"### Requirements\n.*?(?=\n### )", "", template.read_text(encoding="utf-8"), flags=re.S),
                        encoding="utf-8")
    said(locked(project, spec), 1, "Requirements lists no requirement")


# ---- story points -----------------------------------------------------------

@pytest.mark.parametrize("old, new, problem", [
    ("**Story Points**: 3\n", "", "US-001 has no Story Points"),
    ("**Story Points**: 3", "**Story Points**: 4", "Story Points '4' must be one of 1, 2, 3, 5, 8, 13, 21"),
    ("**Story Points**: 3", "**Story Points**: 3\n**Story Points**: 5", "Story Points is given more than once"),
    ("**Requirement**: REQ-001\n", "", "US-001 has no Requirement"),
    ("REQ-001", "REQ-009", "REQ-009 is not in the spec's Requirements table"),
    ("- AC1: Given", "- Given", "acceptance criterion needs an ID such as AC1"),
    ("- AC2:", "- AC1:", "AC1 is listed more than once"),
    ("### US-001: Save a note", "### Save a note", "US-001 is not in docs/product/user_stories.md"),
])
def test_work_on_an_incomplete_story_is_refused(building, old, new, problem):
    building.write(STORIES, STORY.replace(old, new))
    building.commit()
    said(building.assisted(), 2, problem)
    assert not list((building.root / RUNS).glob("*TASK-901*"))


def test_a_story_whose_requirement_lost_its_milestone_is_refused(building):
    building.write(SPEC, re.sub(r"^\| REQ-001 .*", "| REQ-001 | Save notes | |", filled_spec(), flags=re.M))
    building.commit()
    said(building.assisted(), 2, "REQ-001 has no Target Milestone")


def test_build_work_must_name_its_story(building):
    task = {k: v for k, v in BUILD.items() if k != "Story ID"}
    building.board(task)
    said(building.assisted(), 2, "TASK-901 is build work but has no Story ID")
    building.board({**task, "Story ID": "None: sets up the build server"})
    said(building.assisted(), 0, "NEXT GOVERNED FACTORY TASK: TASK-901")


def test_a_story_id_that_cannot_be_read_is_refused(building):
    building.board({**BUILD, "Story ID": "the notes one"})
    said(building.assisted(), 2, "Story ID 'the notes one' must be US-001 or None: <reason>")


@pytest.mark.parametrize("line, problem", [
    ("**Story ID:** US-001", "Story ID must be written as **Story ID**: value"),
    ("**Story ID**: US-001\n**Story ID**: US-002", "Story ID is given more than once"),
])
def test_a_misspelled_or_repeated_story_id_is_refused(building, line, problem):
    building.write(BUILT)
    building.board({**BUILD, "Status": "Done"}, CHECK)
    text = (building.root / "orchestration/tasks.md").read_text(encoding="utf-8")
    start = text.index("TASK-902")
    building.write("orchestration/tasks.md", text[:start] + text[start:].replace("**Story ID**: US-001", line))
    building.commit()
    said(building.assisted(), 2, "TASK-902: " + problem)


def test_the_user_story_agent_cannot_finish_with_a_story_missing_points(project):
    project.write(SPEC, filled_spec())
    project.board({"Owner Agent": "User Story BA", "Evidence Required": f"`{STORIES}`"})
    body = finish("TASK-901", STORIES, STORY.replace("**Story Points**: 3\n", ""))
    said(project.shell(body), 3, "US-001 has no Story Points")
    assert project.result()["outcome"] == "violation: user stories incomplete"
    project.set_status("TASK-901", "Ready")
    project.commit()
    said(project.shell(finish("TASK-901", STORIES, STORY)), 0)


@pytest.mark.parametrize("heading", ["### US-002 Find a note", "### US-002 - Find a note", "## US-002: Find a note",
                                     "#### US-002: Find a note", "**US-002: Find a note**"])
def test_the_user_story_agent_cannot_finish_with_a_story_that_cannot_be_read(project, heading):
    project.write(SPEC, filled_spec())
    project.board({"Owner Agent": "User Story BA", "Evidence Required": f"`{STORIES}`"})
    said(project.shell(finish("TASK-901", STORIES, f"{STORY}\n{heading}\nNo points.\n")), 3, "is not read as a story")


@pytest.mark.parametrize("more, problem", [
    ("### Find a note\n**Requirement**: REQ-001\n**Story Points**: 3\n", "'Find a note' is not read as a story"),
    ("### US-002a: Find a note\n", "'US-002a: Find a note' is not read as a story"),
    ("### US-001 Find a note\n", "'US-001 Find a note' is not read as a story"),
    ("## Later\nSplit from US-007, which was dropped. Notes are open in the US 24 hours a day.\n", ""),
    ("### US-002: Find a note\n**Requirement**: REQ-001\n**Story Points**: 3\n- AC1: Given a note, it is found.\n"
     "AC2 the search ignores case\n", "US-002"),
    ("### US-002: Find a note\n**Requirement**: REQ-001\n**Story Points**: 3\n- AC1: Given a note, it is found.\n"
     "**AC2 search**: ignores case\n", "US-002"),
    ("#### US-001 open questions\n**US-001 depends on nothing**\n", ""),
    ("## US-001 to US-005: Notes epic\n", ""),
    ("## US-001: edge cases\n- AC3: Given two notes, both are stored.\n", "'US-001: edge cases' is not read as a story"),
    ("## US-001: Find a note\n**Story Points**: 3\n", "'US-001: Find a note' is not read as a story"),
    ("**Note**: AC1 covers the happy path.\nAC1 of the earlier draft was dropped.\n", ""),
])
def test_a_story_is_reported_only_when_it_was_meant_as_one(project, more, problem):
    project.write(SPEC, filled_spec())
    project.board({"Owner Agent": "User Story BA", "Evidence Required": f"`{STORIES}`"})
    said(project.shell(finish("TASK-901", STORIES, f"{STORY}\n{more}")), 3 if problem else 0, problem)


def test_the_user_story_agent_may_repair_the_story_its_task_names(building):
    building.write(STORIES, STORY.replace("**Story Points**: 3\n", ""))
    building.board({"Owner Agent": "User Story BA", "Story ID": "US-001", "Evidence Required": f"`{STORIES}`"})
    said(building.shell(finish("TASK-901", STORIES, STORY)), 0)


def test_finished_build_work_needs_no_story_when_tracking_is_turned_on(building):
    old = {k: v for k, v in BUILD.items() if k != "Story ID"}
    building.write(BUILT)
    building.board({**old, "Status": "Done"}, {**BUILD, "Task ID": "TASK-903"})
    said(building.assisted(), 0, "NEXT GOVERNED FACTORY TASK: TASK-903")


def test_a_project_without_story_tracking_may_use_its_own_story_ids(building):
    (building.root / ".governance/story-tracking.md").unlink()
    building.board({**BUILD, "Story ID": "STORY-12"})
    said(building.tool("validate_tasks"), 0)
    board = building.root / "orchestration/tasks.md"
    text = board.read_text(encoding="utf-8")
    building.write("orchestration/tasks.md", text.replace("**Story ID**: STORY-12", "**Story ID:** STORY-12\n**Story ID:** STORY-13"))
    said(building.tool("validate_tasks"), 0)
    said(building.assisted(), 0, "NEXT GOVERNED FACTORY TASK: TASK-901")


def test_a_project_made_before_story_tracking_keeps_working(building):
    marker = building.root / ".governance/story-tracking.md"
    marker.unlink()
    building.write(STORIES, "# Stories\n\nAs an operator, I want to save a note.\n")
    spec = re.sub(r"### Requirements\n.*?(?=\n### )", "### Requirements\n\n- Notes are saved.\n", filled_spec(), flags=re.S)
    said(locked(building, spec), 0)
    building.board({k: v for k, v in BUILD.items() if k != "Story ID"})
    said(building.shell(BUILD_DONE), 0)
    # The operator can turn it on later, and approvals already given stay valid.
    marker.touch()
    building.board({k: v for k, v in BUILD.items() if k != "Story ID"})
    said(building.shell(BUILD_DONE), 2, "TASK-901 is build work but has no Story ID")


# ---- acceptance -------------------------------------------------------------

def test_an_accepted_story_shows_its_start_acceptance_and_time_per_point(building):
    said(building.shell(BUILD_DONE), 0)
    building.commit()
    said(building.shell(finish("TASK-902", CHECKED, ACCEPTED)), 0, "US-001 accepted")
    first, last = (json.loads(p.read_text(encoding="utf-8")) for p in sorted((building.root / RUNS).glob("*-result.json")))
    assert first["story"] == {"id": "US-001"}
    story = last["story"]
    assert (story["id"], story["requirement"], story["points"]) == ("US-001", "REQ-001", 3)
    assert story["started_at_utc"] == first["dispatched_at_utc"]
    assert story["accepted_at_utc"] >= story["started_at_utc"]
    assert story["elapsed_seconds"] >= 0
    metrics = json.loads(building.tool("factory_metrics").stdout)["stories"]
    assert metrics["accepted"] == [story]
    assert metrics["not_accepted"] == []
    assert metrics["points_accepted"] == 3
    assert metrics["hours_per_point"] == round(story["elapsed_seconds"] / 3600 / 3, 2)


@pytest.mark.parametrize("record, problem", [
    (ACCEPTED.replace("Tests: Passed (18 passed, 0 failed)", "Tests: Failed"), "its tests are not recorded as Passed"),
    (ACCEPTED.replace("- Tests: Passed (18 passed, 0 failed)\n", ""), "its tests are not recorded as Passed"),
    (ACCEPTED.replace("AC2: Confirmed", "AC2: Not confirmed"), "AC2 is not Confirmed"),
    (ACCEPTED.replace("AC2: Confirmed", "AC2: Confirmed except for spaces"), "AC2 is not Confirmed"),
    (ACCEPTED.replace("- AC2: Confirmed\n", ""), "AC2 is not Confirmed"),
    (ACCEPTED + "- AC1: Failed\n", "AC1 is not Confirmed"),
    *((ACCEPTED.replace("Passed (18 passed, 0 failed)", result), "its tests are not recorded as Passed")
      for result in ("Passed", "Passed (10 passed, 3 failed)", "Passed (10 passed, 0 failed, 3 crashed)", "Passed (0 passed, 0 failed)",
                     "Passed (0 passed, 0 failed, 5 skipped)", "Passed (10 of 13 passed)", "Passed (no failures except test_save)",
                     "Passed (18 passed, 0 failed) but test_save fails", "Not Passed (18 passed, 0 failed)")),
    (ACCEPTED.replace("AC1: Confirmed", "AC1: Confirmed (3 failed, 10 passed)"), "AC1 is not Confirmed"),
    (ACCEPTED + "  - 3 failed, 10 passed\n", "'- 3 failed, 10 passed' is not a result"),
    (ACCEPTED + "- Tests (browser): Failed\n", "'- Tests (browser): Failed' is not a result"),
    (ACCEPTED + "```\n3 failed, 10 passed\n```\n", "is not a result"),
    (ACCEPTED + "<!-- 3 failed -->\n", "is not a result"),
    (ACCEPTED.replace("US-001", "US-002"), "no new '## Story acceptance: US-001' section"),
    (ACCEPTED + "\n" + ACCEPTED.replace("AC1: Confirmed", "AC1: Failed"), "AC1 is not Confirmed"),
    ("```\n" + ACCEPTED + "```\n", "no new '## Story acceptance: US-001' section"),
])
def test_a_failed_test_or_unconfirmed_criterion_is_not_accepted(building, record, problem):
    said(building.shell(BUILD_DONE), 0)
    building.commit()
    said(building.shell(finish("TASK-902", CHECKED, record)), 3, problem)
    result = building.result()
    assert result["outcome"] == "violation: story not accepted"
    assert result["story"] == {"id": "US-001"}
    metrics = json.loads(building.tool("factory_metrics").stdout)["stories"]
    assert (metrics["accepted"], metrics["not_accepted"]) == ([], ["US-001"])


def test_the_instructions_copied_unchanged_are_not_a_result(building):
    sys.path.insert(0, str(ROOT / "automation"))
    import user_stories
    said(building.shell(BUILD_DONE), 0)
    building.commit()
    packet = "\n".join(user_stories.checking_instructions(building.root, {**CHECK, "Story ID": "US-001"}))
    form = packet[packet.index("## Story acceptance: US-001\n"):]
    refused = building.shell(finish("TASK-902", CHECKED, form))
    said(refused, 3, "its tests are not recorded as Passed")
    assert "is not Confirmed" not in refused.stdout


def test_a_story_with_unfinished_work_is_not_accepted(building):
    building.board({**CHECK, "Dependencies": "None"}, BUILD)
    said(building.shell(finish("TASK-902", CHECKED, ACCEPTED)), 3, "TASK-901 is Ready")
    assert building.result()["outcome"] == "violation: story not accepted"


def test_the_checking_agent_cannot_drop_a_criterion(building):
    said(building.shell(BUILD_DONE), 0)
    building.commit()
    fewer = STORY.replace("- AC2: Given an empty note, when I save it, then it is refused.\n", "")
    body = finish("TASK-902", CHECKED, ACCEPTED.replace("- AC2: Confirmed\n", ""),
                  f"write({STORIES!r}, {fewer!r})")
    said(building.shell(body), 3, "changed docs/product/user_stories.md")
    assert "accepted_at_utc" not in building.result()["story"]
    # The lowered story can't be used later either, even when it has been committed.
    building.set_status("TASK-902", "Ready")
    building.commit()
    again = finish("TASK-902", CHECKED, ACCEPTED.replace("- AC2: Confirmed", "Second look."))
    said(building.shell(again), 2, STORIES)
    building.write(STORIES, STORY)
    building.commit()
    earlier = (building.root / CHECKED).read_text(encoding="utf-8")
    said(building.shell(finish("TASK-902", CHECKED, earlier + "\n" + ACCEPTED)), 0, "US-001 accepted")


def test_a_failed_check_does_not_count_as_the_work_on_a_story(building):
    building.board({**CHECK, "Dependencies": "None"})
    for text in (ACCEPTED, ACCEPTED + "\n" + ACCEPTED.replace("AC1: Confirmed", "AC1: Confirmed (run 2)")):
        said(building.shell(finish("TASK-902", CHECKED, text)), 3, "no finished run built it")
        building.set_status("TASK-902", "Ready")
        building.commit()


@pytest.mark.parametrize("line", [
    "**Note**: one more\n- AC3: Given a full disk, when I save it, then I am told.",
    "AC3 - Given a full disk, when I save it, then I am told.",
    "- AC 3: Given a full disk, when I save it, then I am told.",
    " AC3: Given a full disk, when I save it, then I am told.",
    "**Edge cases**:\n  - AC3: Given a full disk, when I save it, then I am told.",
    "| AC3 | Given a full disk, when I save it, then I am told. |",
])
def test_no_criterion_is_skipped_without_saying_so(building, line):
    said(building.shell(BUILD_DONE), 0)
    building.write(STORIES, STORY + line + "\n")
    building.commit()
    refused = building.shell(finish("TASK-902", CHECKED, ACCEPTED))
    assert refused.returncode in (2, 3)
    assert "AC3 is not Confirmed" in refused.stdout or "needs an ID such as AC1" in refused.stdout


def test_an_old_confirmation_does_not_accept_reworked_software(building):
    said(building.shell(BUILD_DONE), 0)
    building.commit()
    said(building.shell(finish("TASK-902", CHECKED, ACCEPTED)), 0)
    building.set_status("TASK-901", "Ready")
    building.set_status("TASK-902", "Ready")
    building.commit()
    said(building.shell(finish("TASK-901", BUILT, "reworked\n")), 0)
    metrics = json.loads(building.tool("factory_metrics").stdout)["stories"]
    assert (metrics["accepted"], metrics["not_accepted"]) == ([], ["US-001"])
    building.commit()
    said(building.shell(finish("TASK-902", CHECKED, "Looked again.\n\n" + ACCEPTED)), 3, "no new '## Story acceptance: US-001' section")
    building.set_status("TASK-902", "Ready")
    building.commit()
    # The new section may say exactly what the old one said.
    said(building.shell(finish("TASK-902", CHECKED, ACCEPTED + "\n" + ACCEPTED)), 0, "US-001 accepted")


def test_two_stories_may_be_confirmed_in_the_same_words(building):
    building.write(STORIES, STORY + STORY.split("\n", 2)[2].replace("US-001", "US-002"))
    second = "docs/verification/TASK-904/acceptance.md"
    building.board(BUILD, CHECK,
                   {**BUILD, "Task ID": "TASK-903", "Story ID": "US-002", "Evidence Required": "`docs/verification/TASK-903/run.md`"},
                   {**CHECK, "Task ID": "TASK-904", "Story ID": "US-002", "Dependencies": "TASK-903", "Evidence Required": f"`{second}`"})
    for body, story in ((BUILD_DONE, ""), (finish("TASK-902", CHECKED, ACCEPTED), "US-001 accepted"),
                        (finish("TASK-903", "docs/verification/TASK-903/run.md"), ""),
                        (finish("TASK-904", second, ACCEPTED.replace("US-001", "US-002")), "US-002 accepted")):
        said(building.shell(body), 0, story)
        building.commit()


@pytest.mark.parametrize("assisted, note", [
    (False, "\n## Notes\nI could not run anything.\n"), (True, "\n## Notes\nI could not run anything.\n"),
    (False, "I could not run anything.\n"), (False, "### Notes\nI could not run anything.\n"),
])
def test_a_developer_cannot_write_the_confirmation(building, assisted, note):
    said(building.shell(finish("TASK-901", BUILT, more=f"write({CHECKED!r}, {ACCEPTED!r})")), 0)
    building.commit()
    checked = ACCEPTED + note
    if assisted:
        said(building.assisted(), 0)
        building.write(CHECKED, checked)
        building.set_status("TASK-902", "Done")
        done = building.tool("governed_factory", "--check")
    else:
        done = building.shell(finish("TASK-902", CHECKED, checked))
    said(done, 3, "no new '## Story acceptance: US-001' section")
    assert "accepted_at_utc" not in building.result()["story"]


@pytest.mark.parametrize("record", [
    ACCEPTED.replace("0 failed", "0 failed, 2 skipped"),
    ACCEPTED + "\n---\n\n## Proof\nAC1 was checked by hand. An earlier run had 3 failed.\n```\n18 passed in 0.51s\n```\n",
])
def test_the_proof_goes_outside_the_acceptance_section(building, record):
    said(building.shell(BUILD_DONE), 0)
    building.commit()
    said(building.shell(finish("TASK-902", CHECKED, record)), 0, "US-001 accepted")


def test_writing_a_story_is_not_building_it(building):
    writer = {"Task ID": "TASK-900", "Owner Agent": "User Story BA", "Story ID": "US-001", "Evidence Required": f"`{STORIES}`"}
    building.board(writer, {**CHECK, "Dependencies": "None"})
    said(building.shell(finish("TASK-900", STORIES, STORY + "\nReviewed.\n")), 0)
    building.commit()
    said(building.shell(finish("TASK-902", CHECKED, ACCEPTED)), 3, "no finished run built it")


def test_a_story_changed_behind_gits_back_is_noticed(building):
    said(building.shell(BUILD_DONE), 0)
    building.commit()
    fewer = STORY.replace("- AC2: Given an empty note, when I save it, then it is refused.\n", "")
    hide = f"subprocess.run(['git', 'update-index', '--skip-worktree', {STORIES!r}], check=True); write({STORIES!r}, {fewer!r})"
    said(building.shell(finish("TASK-902", CHECKED, ACCEPTED, hide)), 3, f"changed {STORIES}")
    building.set_status("TASK-902", "Ready")
    building.commit()
    said(building.shell(finish("TASK-902", CHECKED, ACCEPTED + "\n" + ACCEPTED)), 2, STORIES)


def test_a_story_changed_only_in_the_git_index_is_noticed(building):
    said(building.shell(BUILD_DONE), 0)
    building.commit()
    fewer = STORY.replace("- AC2: Given an empty note, when I save it, then it is refused.\n", "")
    stage = (f"write({STORIES!r}, {fewer!r}); subprocess.run(['git', 'add', {STORIES!r}], check=True); "
             f"write({STORIES!r}, {STORY!r})")
    said(building.shell(finish("TASK-902", CHECKED, ACCEPTED, stage)), 3, f"changed {STORIES}")


@pytest.mark.parametrize("tracked", [True, False])
def test_a_control_file_git_ignores_is_still_watched(building, tracked):
    if not tracked:
        (building.root / ".governance/story-tracking.md").unlink()
        building.commit()
    settings = ".claude/settings.local.json"
    said(building.shell(finish("TASK-901", BUILT, more=f"write({settings!r}, '{{}}')")), 3, f"after dispatch: {settings}")


def test_turning_tracking_off_during_a_run_does_not_hide_a_changed_story(building):
    more = f"write({STORIES!r}, {STORY.replace('AC2: Given', 'AC2: Maybe, given')!r}); os.remove('.governance/story-tracking.md')"
    said(building.shell(finish("TASK-901", BUILT, more=more)), 3, STORIES)
    (building.root / ".governance/story-tracking.md").touch()
    building.set_status("TASK-901", "Ready")
    building.commit()
    said(building.shell(finish("TASK-901", BUILT, "again\n")), 2, STORIES)


def test_a_confirmation_file_saved_by_windows_powershell_is_read(building):
    said(building.shell(BUILD_DONE), 0)
    building.commit()
    said(building.shell(finish("TASK-902", CHECKED, "\ufeff" + ACCEPTED)), 0, "US-001 accepted")


def test_time_runs_from_the_first_work_on_the_story_to_its_acceptance(building):
    sys.path.insert(0, str(ROOT / "automation"))
    import user_stories
    tasks = [BUILD | {"Status": "Done"}, CHECK | {"Status": "Done"}]
    def run(task, started, **more):
        owner = {"TASK-900": "User Story BA", "TASK-902": "QA Engineer"}.get(task, "Backend Developer")
        return {"task_id": task, "owner": owner, "story": {"id": "US-001"}, "dispatched_at_utc": started, "outcome": "pass", "checks": {}, **more}
    records = [run("TASK-800", "2027-01-01T00:00:00Z", story={"id": "US-002"}),
               run("TASK-900", "2027-01-02T00:00:00Z"),
               run("TASK-901", "2027-01-04T10:00:00Z", dispatch_phase="plan"),
               run("TASK-901", "2027-01-04T12:00:00Z"),
               run("TASK-902", "2027-01-04T09:00:00Z", outcome="violation: story not accepted")]
    problems, story = user_stories.acceptance(building.root, tasks[1], tasks, records, ACCEPTED.splitlines()[1:],
                                              "2027-01-04T16:00:00Z")
    assert problems == []
    assert (story["started_at_utc"], story["elapsed_seconds"]) == ("2027-01-04T10:00:00Z", 6 * 3600)


def test_assisted_work_is_accepted_the_same_way(building):
    said(building.assisted(), 0)
    building.write(BUILT)
    building.set_status("TASK-901", "Done")
    said(building.assisted(), 0, "## Story acceptance: US-001")  # the QA packet says what to record
    building.write(CHECKED, ACCEPTED)
    building.set_status("TASK-902", "Done")
    said(building.tool("governed_factory", "--check"), 0, "US-001 accepted")
    assert building.result()["story"]["points"] == 3


def test_the_operator_may_correct_a_story_while_it_is_open(building):
    said(building.assisted(), 0)
    building.write(STORIES, STORY.replace("Points**: 3", "Points**: 5"))
    building.commit()
    building.write(BUILT)
    building.set_status("TASK-901", "Done")
    said(building.tool("governed_factory", "--check"), 0)
