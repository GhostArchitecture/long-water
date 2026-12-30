# SONIC CORNUCOPIA - HANDOFF NOTE

Current build: 21 (2026-12-30)
Written by Dev C from Vernier's handover package. Approved by Jared,
2026-12-30. This file is the shared record: whoever picks up the work
reads it first and updates it last.

Jared decides. Vernier writes specs and tests. Dev C writes code.
Every test names its version, its device and what was done.

## HOW THIS WAS CHECKED

[CODE] read in the build.
[RUN]  version 21 driven in desktop Chromium at iPhone size (390 x 844),
       with generated test songs and a simulated finger.
[HAND] only Jared's iPhone can settle it.

Not covered: Safari's engine, a real iPhone, a real hand on camera.
This is Dev C's audit of what exists. It is not acceptance. That is
Vernier's.

## 1. FIXED IN 21

Both were found in Jared's iPhone recording of version 20.

F4. SAME NAME ON BOTH SIDES. Two songs with one title should show their
    artists. They did not if one title carried something extra in
    brackets, such as the "(1)" a second download gets. Bracketed
    endings no longer count when titles are compared. [RUN]
    CORRECTION: the version 20 note said this worked. It had only been
    tested with identical titles.
F5. "I CAN'T SEE YOUR HAND" OUTSTAYED THE LOSS. The line stood for a
    fixed five seconds, even with the hand back, and hid the prompts for
    pointing and for the fist. It now clears as soon as the hand is
    seen, but never sooner than nine tenths of a second after it
    appears. [RUN, with a scripted hand and no camera]

## 1B. FIXED IN 20

F1. DEAD TAP. While the orb leads, the old song said "tap to send off"
    but ignored the tap. It now says "going out". The offer comes back
    the moment Jared or Together leads. [RUN]
F2. SLOW RELEASE OF SINK. A fist closed while under now keeps Sink as
    well as Catch. Open it slowly and both let go over two beats, copy
    "Letting go." Open it fast and both drop at once. The slow rise is
    written into the kept path. FMT stays 3. [RUN, with a synthetic hand
    and no camera]
    NOTE FOR VERNIER: this changes one thing about the fist sign. In 19,
    closing a fist while under dropped Sink at once. Pulling the hand
    back out of Sink is unchanged. Still untested by a real hand: in the
    recording the hand left Sink before the fist closed.
F3. THE GLUT COUNTED HITS TWICE. Its x1.3 was applied to each hit and
    again to the total, so a hit landed at 0.135. It now lands at 0.104,
    as specified. [RUN]

## 2. DECIDED BY JARED, 2026-12-30: KEEP ALL FOUR

The build differs from the written spec here, and the build stands.

D1. ORB FRINGE COLOR. Each song wears its own dye, and two that are too
    close are pulled apart. Replaces "outgoing warm, incoming cool" in
    specs 1.3 and 1.8.
D2. COURT COUNT. 20 courts, 11 scenes. Replaces "no more shipped courts"
    in specs 1.1 and 1.2. Twelve of the courts have no written spec.
D3. STRIKES. Off until switched on, each time the page is opened,
    because they open the microphone.
D4. ADDED WORDS. The coaching line for a half-read Pattern, the "slap
    your lap three times" setup line and the microphone failure lines
    are approved copy.

## 3. SPEC BY SPEC

1.1 IMPROVEMENT THEORY - BUILT
    All eight theories are in, or were retired by the version 6 brief.
    The "no seventh court" rule is retired. See D2.

1.2 PROJECT ORB - BUILT
    Verified by Vernier at v7. Since then the Canal Lock scene became
    The Balance. It still shows whenever two songs cross.

1.3 CHROME - BUILT, PARTLY REPLACED
    Built: split, velocity and resistance fringe, meniscus, etched
    sigils, gunmetal gauges, flat metal for reduced transparency.
    Changed: fringe color (D1). Fringe on the courts now appears only at
    a valence front, as 1.8 asks. A slow breathing was added while the
    orb leads, from the Issue 3 hotfix.

1.4 TECHNIQUE CATALOG - NOT BUILT, NEVER COMMISSIONED
    Exception: pinching to pin a band works on camera, not by touch.
    Leverage, touch axis lock, the rock, precession steering, spinback,
    pendulum and pressure depth do not exist.

1.5 CAMERA - BUILT
    Changed: Air is a lean of the hand, like a clock hand, not a palm
    turn. Turning the palm away lets go. Pointing was added as a call.
    If tracking is too slow for Air, the app says so and hands Air back
    to touch.

1.6 ISSUES REGISTER
    1 Doubled buttons      BUILT v14. Play row CLOSED on v20;
                           Tune sub-tabs unruled, so the issue
                           stays OPEN. See section 4
    2 Lost Stop / Done     BUILT. Stop acts on press alone [RUN]
    3 Static middles       BUILT v14. Feel is [HAND]
    4 Cut-off names        BUILT v14, repaired v21 (F4). One title
                           shows the artists; one artist shows the
                           titles [RUN]. A very long name can still lose
                           whole words.
    5 Sticky-bar clipping  BUILT v14 and v16
    6 Kept blends          WORKS by touch. Replay gap: median 0, worst
                           5.4 of 100. The bar is 0 and 16. One
                           performance [RUN]. Camera replay is [HAND]
    7 Camera in the app    CLOSED. Commit 11 records it working in the
                           installed iPhone app; Jared has played it
                           there.

1.7 / 1.8 VALENCE - BUILT
    All eight courts have their assigned archetype and material. At rest
    all eight are natural, with no plate. Orb valence peaked at 0.850,
    the cap. Nothing about valence is stored. [RUN]
    Changed: "Full Horn" is now "Full Bore". Normal playback weighs how
    much louder the song just got, not loudness alone.

1.9 NAVIGATION REPAIR
    N1 Scene name doubling    CONTROL REMOVED. v17 took Scene and Dye off
                              the Stage. Only Clear is left there.
    N2 Banner over Tune       FIXED. 0 frames [RUN]
    N3 Doubled card grids     FIXED. 0 frames at 400, 120, 40 ms [RUN]
    N4 Under the tab bar      FIXED. Tightest clearance 34 px [RUN]
                              Changed: a fixed 104 px, not measured from
                              the bar as specified.
    N5 Pill rows              FIXED. Both pinned, no overlap [RUN]
    N6 Make one overlap       FIXED. 0 frames [RUN]
    Control: the same check on v15 did catch N2 and N5. It was not shown
    to catch N3 or N6 on an older build.

1.10 / 1.11 CONDUCTOR'S CANT - BUILT
    All six phrases and all four strikes are in the code, with the
    specified words. Tested without hands: Hold froze the crossing while
    the songs ran on, and Cut landed on the beat. [RUN]
    FMT 3 REPORT, as 1.11 requires: a Chest Pat mark is stored as an
    entry in the moves list, not as a flag on a place. FMT stays 3.
    Version 17 ignores the mark and loads the rest.
    Changed: strikes use a second slap detector and a body tracker (about
    5 MB more), not the existing analysis. The old one hears beats, not
    slaps, and the hand tracker cannot see a lap or chest.

## 4. ISSUE 1: PLAY ROW CLOSED, TUNE OPEN

VERNIER'S VERDICT, 2026-12-30, on the owner's iPhone recording of
version 20, read from the MP4 at native 30 fps:
- Play row: no doubled frames. The swap fades as one unit and cuts
  over (64.53 to 64.57, the Next crossing). The second completion has
  a blank frame where the row was, as built.
- Crossing 1 started from the Shape page's Play. Crossing 2 started
  with Next. Crossing 3 started on the Play surface, by tapping the
  outgoing card. An earlier line here said two starts with Next.
- The blended frame first reported at 1:04 was in the chat client's
  one-a-second preview of the upload, not in the file.

Version 21 did not change the row-swap code [CODE]. It has not been
recorded again.

STILL OPEN: Tune sub-tab switching, which the issue and its settling
test include. To settle it, record on version 21: open Tune, tap
Courts, Equalizer, Make one, Courts.

STANDING RULE: rule on native frames from the file, never on a
preview strip.

Issue 3 is not settled by the v20 recording. The orb led for only
about five seconds.

## 5. CORRECTIONS TO VERNIER'S RECORD

- The app is plain JavaScript. Spec 1.11 says React. Spec 1.8 is right.
- The six tabs are Stage, Tracks, Blend, Tune, Dye, Launch. Spec 1.9
  lists Play and More, which do not exist.
- Spec 1.9's settling test starts with 20 taps on Scene. That button is
  gone, so step 1 needs rewriting.
- Demo 6, Listen going near-black: not reproduced. In a silent room all
  eight courts stay lit. [RUN]

## 6. NEXT, BY OWNER

OWNER  Record the Tune clip (section 4) and send it to Vernier.
       Run CONDUCTOR_SCRIPT.md when it suits, on version 21,
       including B12 (Sink and fist). If the BabyTron or Von0ff1700
       track has a clear beat, send Dev C the file: the app found no
       steady pulse in either.
VERNIER  Rule on the Tune clip. Rewrite step 1 of the 1.9 settling
       test.
DEV C  The pulse question, once a file arrives.

B8 (does a fast fist-opening do nothing?) is withdrawn by Dev C:
spec P6 says a fast opening is not a Release, so it drops the hold at
once, and the build matches. CONDUCTOR_SCRIPT.md gives the check.
