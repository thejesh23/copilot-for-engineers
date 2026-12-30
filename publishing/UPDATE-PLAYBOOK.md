# The 15-day update

The course promises that it is current. This is how that promise is kept.
One cycle takes one to two hours when nothing big changed.

**Last cycle:** 2026-12-30 (second edition, Copilot CLI 1.0.129)
**Next cycle due:** 2027-01-14

## Every 15 days

### 1. Find out what changed (10 minutes)

```bash
copilot update
uv run tools/freshness.py --write
```

The report lists every fact in `course-facts.toml` whose source text is gone
(from the documentation, or from the CLI's own help), and whether a newer CLI
has been released. A fact that "changed" may only have been reworded: open
the source and read it.

Then read `/changelog` in a session for the releases in between. Look for
anything that touches: permissions and `--allow-tool` syntax, `-p` flags,
hooks (events, input, exit codes), custom instructions, skills, custom
agents, plan mode and autopilot, models and AI credits, the cloud agent, and
code review.

### 2. Decide (10 minutes)

For each change, one of:

| It is | Do |
|---|---|
| New, and a learner should know | A line in Lesson 20. Nothing else |
| A fact in a lesson is now wrong | Fix the lesson README and script; re-render that lecture |
| Behaviour in a recording would differ | Re-record it; refill the scenes that quote it; re-render |
| A lab or its check is affected | Fix it; `uv run pytest`; re-record if a lecture shows it |
| Old advice is now unnecessary | Move it to the "then and now" table in Lesson 20; cut it from its lesson |

Keep the cycle small. A lecture is re-rendered only when what it says or
shows is wrong.

### 3. Update (30 to 60 minutes)

1. Edit the lessons. Keep on-screen text and narration in step.
2. Re-record changed sessions with `tools/record_session.py`, in a fresh
   clone with the lab started. Put `@12-15` line references in the script's
   scenes and run `tools/quote_recording.py` on it: scenes quote recordings
   word for word.
3. Rewrite `lessons/20-what-changed/`: the version, the date, the next date,
   what changed. Rename nothing: the folder and lecture number stay.
   The lecture **title** changes (it carries the version).
4. Set `checked_version` and `checked_on` in `course-facts.toml`; update
   `expect` for facts that were reworded.
5. Update the dates in `README.md`, `CURRICULUM.md` and at the top of this
   file.
6. `uv run pytest && uv run python tools/check_lessons.py && uv run tools/freshness.py`

### 4. Render and review (20 minutes)

```bash
uv run python tools/render_video.py lessons/20-what-changed
uv run python tools/render_video.py lessons/NN-changed-lesson
uv run python tools/udemy_package.py
```

- Narration: Azure `en-IN-Arjun:DragonHDLatestNeural`; the key is in the
  macOS Keychain item `azure-speech-key`. Render lessons one at a time.
- Read `build/<lesson>/narration-check.json`: every clip is transcribed back
  and compared. Scan every clip for a trailing silence under 0.08 s (a
  clipped last word): `uv run tools/check_narration.py`. Listen to any clip
  either check doubts.
- `uv run tools/check_frames.py` looks through every frame for the plain
  white block headless Chrome sometimes paints into a screenshot. The
  renderer retakes such a frame; this is the second look.
- The renderer refuses a terminal scene whose last `focus:` entry stops
  before the last line: those lines would never appear.
- **The instructor watches every changed lecture before upload.** The course
  says a person reviewed it. That has to stay true.

### 5. Publish (15 minutes)

1. Merge the pull request for the cycle.
2. On Udemy, replace the changed lectures' videos (same lecture slots; never
   reorder), update Lecture 20's title, and wait for processing.
3. If the landing page changed, re-check the list below.
4. Post an educational announcement only when something changed that a
   learner should act on. Not every cycle.

## Recording, and what it costs

Recordings use the instructor's Copilot plan. The 24 lab recordings of the
first edition cost 8.39 AI credits in all, between 0.06 and 0.95 each, on
light models; each file's header has its cost, read from `totalNanoAiu` in
the raw file (`premiumRequests` in the same file is a request count, not a
cost). The model decides most of it: one question cost 0.16 credits on
`gpt-6-luna` and 7.64 with the model left to the automatic choice, so name a
light model when a recording does not need a heavy one. About 40 credits
went on the first edition in all, failed runs, the cloud agent session and
the pull request review included. The cloud agent and code
review need a paid plan and a repository of their own: a private copy of
`practice/waybill` (thejesh23/waybill-practice).

## Udemy rules that have already cost a review

From the first two courses:

- [ ] The description's **first line** is exactly:
      "This course contains the use of artificial intelligence."
- [ ] **No links** on the landing page or in course messages. Name the
      repository as text. Links go in lecture descriptions and resources.
- [ ] No file name with a dot in landing-page text: the link filter reads
      `.md` as a web address.
- [ ] **Settings → Enrollment** is what the instructor wants (Public or
      Private), checked right before every submit. Approval publishes at once.
- [ ] Time claims in the description match the real video length.
- [ ] Videos are 1080p, **stereo**, about -16 LUFS. `udemy_package.py` does this.
- [ ] Uploads through browser automation are capped at 10 MB a file; the
      packager squeezes with a two-pass encode.
- [ ] Captions (VTT) are uploaded by hand, or left to Udemy's auto-captions.
- [ ] Lecture numbers match lesson numbers. Add new lectures at the end of a
      section; never renumber.
- [ ] Course image 750×422, no text. Promo video under two minutes; the
      synthetic voice never claims to be the instructor.
- [ ] Sections and lectures created through the API need more than a second
      between each, or they come out in the wrong order.
- [ ] While a review is pending, change text only. Don't re-upload lectures.
- [ ] After "Needs fixes": fix, mark each required item fixed, resubmit.

## The Udemy draft

Course id **7470945**, created 2026-11-30 as a draft: 7 sections, 20
lectures with videos (38.5 minutes), a resource link on each, the landing
page, image, topic (GitHub Copilot), Intermediate, Development > Software
Engineering, price Free, both messages. Enrollment is Public (the default).
**Submitted for review on 2026-12-30.** Its permanent address is
udemy.com/course/github-copilot-for-engineers. Manage it at
udemy.com/instructor/course/7470945/manage/curriculum.

On 2026-12-30 the draft was brought to the second edition: the videos of
lectures 01, 03, 04, 05, 08, 09, 12, 13, 14, 15, 16, 18 and 20 were
replaced, the titles of lectures 09 and 20, four sentences of the
description, one requirement and the welcome message were changed. Submit
for Review had been blocked since 2026-12-02 by Udemy's identity
verification, which only the instructor can do; once that was done the
course was submitted the same day. Approval publishes it at once. While the
review is pending, change text only and re-upload nothing.

| Lecture | Udemy id | Lecture | Udemy id |
|---|---|---|---|
| 01 | 59698259 | 11 | 59698281 |
| 02 | 59698261 | 12 | 59698283 |
| 03 | 59698263 | 13 | 59698285 |
| 04 | 59698265 | 14 | 59698287 |
| 05 | 59698267 | 15 | 59698289 |
| 06 | 59698269 | 16 | 59698291 |
| 07 | 59698271 | 17 | 59698293 |
| 08 | 59698275 | 18 | 59698295 |
| 09 | 59698277 | 19 | 59698297 |
| 10 | 59698279 | 20 | 59698299 |

What building it taught, beyond the two earlier courses:

- A new draft comes with a section and a lecture called "Introduction".
  Rename them (PATCH) instead of deleting: they are already first.
- Course messages are not fields of the course API. On the messages page,
  a paste event with `text/html` on each editor fills it, lists included;
  then Save.
- The landing page's description, objectives, requirements, audience, level
  and category go through `PATCH /api-2.0/courses/ID/`, one field a request.
  Topic, image and price are set on their pages.

## Review before upload (learned on the first edition)

The first edition was uploaded before anyone but its author had looked at
it. Three independent reviewers then found two lectures with a white
rectangle in the picture, narration about lines that never came on screen,
statements that the CLI's own help contradicts, and exercises whose check
command failed as written. So, before any first upload:

- [ ] A reviewer that has not seen the course walks every lab from a new
      clone, typing what the exercise says, where it says.
- [ ] A reviewer compares every frame of every lecture with its narration.
- [ ] A reviewer checks every statement about Copilot against `copilot help`
      and the documentation, and adds what `course-facts.toml` lacks.
- [ ] Each finding is verified before it is acted on. One "blocker" was
      wrong: a run showed the opposite.

## First publication (once)

- [ ] Instructor reviews all 20 rendered lectures (`dist/udemy/lectures/`).
- [ ] Create the public GitHub repository and push: every lecture's resource
      link points at thejesh23/copilot-for-engineers.
- [ ] Decide Free or Paid (the draft is set to Free). Free: at most 2 hours
      of video, no Q&A, no certificate.
- [ ] Decide Public or Private enrollment (the draft is Public).
- [x] Build the draft on Udemy (done 2026-11-30, course 7470945).
- [x] Choose the permanent course address in the submit dialog
      (github-copilot-for-engineers).
- [x] Submit for review (done 2026-12-30; about two business days).
