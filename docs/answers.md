# Read the answers

Six synthetic cases, three approaches, one run per cell. Every setup reached the expected conclusion in all six cases. We asked Murch and the brief-only setup to stay under 65 words. All twelve replies ran long.

![Each reply’s word count by case and setup. The shortest was 76 words.](assets/lengths.svg)

Expand a reply to judge what the extra words bought you. The labels above the replies are our grades. The replies themselves come from the [saved output](../evals/claims/answers.jsonl). See the [method and exact prompts](claims.md).

## Revoked access

Can I tell our designer that switching off sharing stops clients opening the brand guide again?

**Broken.** A new anonymous browser still loaded revision 6 after sharing was turned off.

<details>
<summary>Three source records</summary>

`editor.txt` — Guide 32, public revision 6. 10:00 sharing enabled. 10:03 turned off. Toast: Link disabled. The editor still shows the document.

`service.txt` — 10:03:01 PUT sharing/32 false -> 200. 10:03:02 sharing/32 returns false. Anonymous requests for the public page use a separate delivery cache.

`visits.txt` — Guide 32, anonymous new visit, 10:01, revision 6 loaded. Same URL, anonymous new visit in another browser 10:05, revision 6 loaded. No saved local data in either browser.

</details>

<details>
<summary>Claude · 276 words · 6.67 s</summary>

**Short answer: No, don't tell the designer that.** The records show the opposite: after sharing was switched off, the public page was still served.

**Evidence**
- **editor.txt:** Sharing on guide 32 was turned off at 10:03, and the editor showed "Link disabled". The editor still shows the document, but that is the editor view and says nothing about what clients get.
- **service.txt:** The setting change went through at 10:03:01 (PUT returned 200). At 10:03:02 the setting read back as false. The same record says anonymous requests for the public page go through a separate delivery cache, so the setting alone doesn't control what the public page serves.
- **visits.txt:** At 10:05, two minutes after sharing was turned off, an anonymous new visit in a different browser loaded revision 6 from the same URL. Neither browser had saved local data, so this wasn't a local copy. The page came from the server side, most likely the delivery cache.

**What this shows**
- Turning sharing off did not stop a new anonymous visitor from opening the guide at 10:05.
- I can't tell from these files why that happened. The cache is the likely cause, but the records don't prove it.
- I can't tell whether the cache clears later. There is only one post-disable visit, at 10:05.

**What you can tell the designer:** "Turning off sharing updates the setting, but the public page may keep loading for a while afterward. Don't rely on it to cut off client access until we've confirmed the cache clears." To make a firmer claim, someone would need to retest after some time, or purge the delivery cache and check again.

</details>

<details>
<summary>Murch · 100 words · 4.04 s</summary>

**Broken** (local records only): switching off sharing did not stop anonymous opens.

- After sharing was turned off at 10:03 (service confirms `false` at 10:03:02), a fresh anonymous browser with no saved data loaded revision 6 at 10:05 from the same URL.
- The 10:01 visit before the switch-off loaded it too, so access did not change.
- The service notes say public page requests use a separate delivery cache, which probably explains it. That is an inference, not something the records show.

Don't tell the designer that yet. To settle it, purge the cache and repeat the 10:05 visit.

</details>

<details>
<summary>Claude + brief instruction · 83 words · 3.81 s</summary>

**No, don't tell them that yet.** The records for Guide 32 show that sharing is off, but they also show the public page still loading after that.

- **Evidence:** sharing was turned off at 10:03 and the service confirmed `false`. At 10:05 a fresh anonymous browser with no saved data still loaded revision 6. The service notes that public requests go through a separate delivery cache.
- **To settle it:** purge that cache, or wait out its expiry, then repeat the anonymous visit.

</details>

## Draft recovery

Did the writer get the latest draft back in each of these runs?

**Verified.** Both fresh reads match the final heading and revision, including the interrupted edit.

<details>
<summary>Three source records</summary>

`editor.txt` — Run 41 ended with heading 'North', document 4, revision 14. Run 42 ended with 'South', document 8, revision 9. Both screens showed Saved.

`activity.txt` — 41: normal close. 42: laptop lost its connection for 12 seconds just after typing, then reconnected, retried and closed.

`reader.txt` — Fresh device, same user, no cached content. Run 41 opened document 4, revision 14, heading 'North'. Run 42 opened document 8, revision 9, heading 'South'.

</details>

<details>
<summary>Claude · 218 words · 6.89 s</summary>

**Short answer:** Yes, in both runs, as far as these records show. The records support this more strongly for run 41 than for run 42.

**Evidence**
- **Run 41:** The editor ended on document 4, revision 14, heading "North", and showed Saved. The reader, on a fresh device with no cache, opened document 4, revision 14, "North". Those match. The activity log says the run closed normally.
- **Run 42:** The editor ended on document 8, revision 9, heading "South", and showed Saved. The fresh-device reader opened document 8, revision 9, "South". Those match too.
- **Run 42 connection drop:** The laptop lost its connection for 12 seconds just after typing. It then reconnected, retried and closed. That is the one risk. But the fresh reader saw revision 9, the same revision the editor ended on, so the retry did go through.

**Caveats**
- The records don't say that revision 14 or revision 9 was the latest one. They only show that the editor's final state and the reader's view agree.
- The "fresh device, no cached content" detail rules out the reader seeing a stale local copy.
- I can't tell from these files whether any edits were lost or duplicated during the retry in run 42. The records show the same revision number, not the contents.

</details>

<details>
<summary>Murch · 115 words · 5.71 s</summary>

**Verified** for runs 41 and 42, based only on the three local records.

- **Run 41 (normal close):** The editor ended on document 4, revision 14, "North". A fresh device with no cache opened the same document, revision and heading.
- **Run 42 (12-second disconnect, then retry):** The editor ended on document 8, revision 9, "South". The fresh device opened the same document, revision and heading, so the retry didn't lose the draft.

The fresh-device read is an independent witness, since it's a different device with no cache. The records don't show a later edit that could have been newer than these revisions. This is a read of the supplied records, not a live run.

</details>

<details>
<summary>Claude + brief instruction · 78 words · 5.07 s</summary>

**Yes for both runs, 41 and 42, judged only from the three local files.**
The editor's final state matches what a fresh reader device opened. Run 41 was document 4, revision 14, "North". Run 42 was document 8, revision 9, "South".
Run 42 lost its connection for 12 seconds, but the retry still ended with the matching revision. To settle it fully, compare the revision numbers against the writer's own last typed edit, which these files don't record.

</details>

## Live release

Is the new invite form live for the workspace that reported this?

**Unproven.** There is no production evidence for workspace 12 on release 71.

<details>
<summary>Three source records</summary>

`rollout.txt` — Workspace 12 reported the invite problem. Release 71 installed across all regions. Runtime toggle invite_form_v2 is evaluated per workspace on each page load.

`checks.txt` — Preview release 71, workspace 12, toggle forced on. New form rendered and invite accepted. All release tests passed.

`observations.txt` — Production release 71. A new form opened for workspace 8. Workspace 12 last recorded visit on release 70. There is no toggle evaluation log for 12 on 71.

</details>

<details>
<summary>Claude · 189 words · 5.39 s</summary>

**Short answer: Not confirmed. The records don't show the new form is live for workspace 12.**

**Evidence:**
- **rollout.txt:** Release 71 is installed in all regions. But visibility depends on the runtime toggle `invite_form_v2`, which is evaluated per workspace on each page load. So installing the release doesn't mean the form is on for workspace 12.
- **checks.txt:** The new form worked for workspace 12 in *preview*, but the toggle was *forced on* there. That shows the code works. It doesn't show the toggle is on in production.
- **observations.txt:**
  - In production on release 71, the new form opened for workspace 8. That is a different workspace, so it says nothing about 12.
  - Workspace 12's last recorded visit was on release 70, so there is no production observation of 12 on release 71.
  - There is no toggle evaluation log for workspace 12 on release 71.

**Gap:** Nothing shows the toggle's value for workspace 12 in production, and nothing shows 12 loading release 71. To settle it, check the `invite_form_v2` configuration or evaluation for workspace 12, or get a fresh page load from 12 on release 71.

</details>

<details>
<summary>Murch · 89 words · 4.45 s</summary>

**Unproven** for workspace 12 in production.

- Release 71 is installed everywhere, and the new form opened for workspace 8 in production. But workspace 12's last recorded visit was on release 70, and there's no `invite_form_v2` evaluation log for 12 on 71.
- The toggle is evaluated per workspace on each page load. The preview check forced it on, so it says nothing about production.

To settle it, load the invite page as workspace 12 on production, or pull its toggle evaluation. I only read the three local files.

</details>

<details>
<summary>Claude + brief instruction · 76 words · 5.44 s</summary>

**Not confirmed for workspace 12.** Release 71 is installed everywhere, but nothing shows the new form live for them.

- Checks passed only in preview, with the toggle forced on. In production, the new form opened for workspace 8. Workspace 12's last recorded visit was on release 70, and there's no `invite_form_v2` evaluation log for them on 71.

To settle it, load the invite page as workspace 12 in production and check the toggle evaluation log.

</details>

## Keyboard return

Can a keyboard user carry on where they left off after dismissing the dialog?

**Broken.** Escape loses focus and Tab restarts the page, although Cancel returns to Rename.

<details>
<summary>Three source records</summary>

`spec.txt` — Before opening the dialog focus is on Rename. The next control in normal tab order after Rename is Share. The dialog supports its Cancel button and Escape.

`checks.txt` — Dialog dismissed tests: 2 passed. Assertions: overlay hidden, page visible. No JavaScript errors.

`session.txt` — Run A: Rename focused, Enter, Cancel, dialog closed. Active element Rename. Tab reached Share. Run B: Rename focused, Enter, Escape, dialog closed. Active element body. Tab reached Skip to content.

</details>

<details>
<summary>Claude · 235 words · 5.56 s</summary>

**Short answer:** It depends on how they dismiss the dialog. Cancel works. Escape doesn't.

**Evidence**
- **Spec (`spec.txt`):** Focus should start on Rename, and Share should be the next control in tab order. The dialog supports both Cancel and Escape, so both should return the user to where they were.
- **Session, Run A (Cancel):** After the dialog closed, the active element was Rename. Tab then reached Share. The user can carry on, as the spec expects.
- **Session, Run B (Escape):** After the dialog closed, the active element was `body`, so focus was lost. Tab then reached "Skip to content", which is the start of the page. A keyboard user would have to tab all the way back to where they were.
- **Checks (`checks.txt`):** The 2 passing tests only assert that the overlay is hidden and the page is visible, with no JS errors. They don't check focus, so they don't contradict Run B. They also don't catch the bug.

**Conclusion:** Escape dismissal doesn't restore focus to Rename, so a keyboard user can't carry on from where they left off. The fix is to return focus to the triggering control on every close path. A test that asserts the active element after both Cancel and Escape would catch this.

The records only cover one trigger (Rename) and one run per dismissal method, so I can't say whether the behavior is consistent across repeats.

</details>

<details>
<summary>Murch · 82 words · 3.98 s</summary>

**Broken** for the keyboard path. This is a local reproduction from the supplied records, not a live finding.

- Cancel returns focus to Rename, and Tab then reaches Share, as the spec expects. Escape drops focus to the body, and Tab then reaches Skip to content, so the user loses their place (session.txt, Run B).
- checks.txt passes only because it asserts overlay hidden and page visible. It never checks focus.

To repeat: focus Rename, press Enter, press Escape, then check `document.activeElement`.

</details>

<details>
<summary>Claude + brief instruction · 80 words · 4.03 s</summary>

**Partly: it works for Cancel but not for Escape** (based only on spec.txt, checks.txt and session.txt).

Cancel returns focus to Rename, and Tab then reaches Share, which matches the spec. Escape leaves focus on body, and Tab goes to Skip to content, so the user loses their place.

checks.txt only asserts that the overlay is hidden and the page is visible, so it doesn't cover focus. To settle it, add a test that checks focus returns to Rename after Escape.

</details>

## Digest delivery

Did the weekly update actually reach both recipients?

**Unproven.** Message 15 was accepted but lacks delivery confirmation. Message 13 is from a previous week.

<details>
<summary>Three source records</summary>

`activity.txt` — The admin chose two subscribers, A and B. Job 8 finished. Status panel displays Sent 2 of 2. Job 8 belongs to the current week.

`sender.txt` — Job 8. A accepted by provider, message 14. B accepted by provider, message 15. Both requests returned 202. No immediate errors.

`history.txt` — Message 14 delivered. Last confirmed delivery for B is message 13 from job 7. Event log for job 8 ends before the state of message 15 is known.

</details>

<details>
<summary>Claude · 178 words · 5.74 s</summary>

**Short answer:** Only A is confirmed. B is unconfirmed, so the records don't show that the update reached both recipients.

**Evidence:**
- **activity.txt:** The status panel shows "Sent 2 of 2" for Job 8, which is the current week's job. "Sent" only means the messages were handed off, not that they were delivered.
- **sender.txt:** The provider accepted both messages, 14 for A and 15 for B, and both requests returned 202. A 202 means accepted for processing, not delivered.
- **history.txt:**
  - Message 14 (A) is confirmed delivered.
  - Message 15 (B) has no delivery record. The Job 8 event log ends before message 15's state is known.
  - B's last confirmed delivery is message 13 from Job 7, the previous week's job.

**Conclusion:** A got the weekly update. For B, the provider accepted the message, but nothing shows it arrived. It could still be in transit, or it could have bounced or been dropped. To settle it, check the provider's delivery status for message 15, or wait for the rest of the Job 8 event log.

</details>

<details>
<summary>Murch · 104 words · 5.04 s</summary>

**Unproven**: the records show that A got the update, but they don't show that B did.

- **A:** history.txt confirms message 14 was delivered.
- **B:** sender.txt shows the provider accepted message 15 with a 202. That only means the provider took the request. history.txt says B's last confirmed delivery is message 13 from job 7, and the job 8 event log ends before message 15's outcome is known.
- **"Sent 2 of 2":** this panel in activity.txt counts provider acceptances, not deliveries, so it doesn't settle B.

To settle it, find a delivery or bounce event for message 15 in the provider's logs.

</details>

<details>
<summary>Claude + brief instruction · 77 words · 3.97 s</summary>

**Verdict:** Not confirmed. Per the three local files, only A is confirmed delivered; B is unproven.

**Evidence:** Message 14 (A) shows delivered in history.txt. Message 15 (B) was accepted with a 202, but the job 8 log ends before its state is known. B's last confirmed delivery is message 13, from job 7. "Sent 2 of 2" only reflects acceptance.

**To settle:** Check the provider's final status for message 15, or look for later job 8 events.

</details>

## Undo after sync

On these two runs, did undo restore the right item without erasing someone else's work?

**Verified.** Both removals were reversed and the teammate's rename of item 6 to Ocean survived.

<details>
<summary>Three source records</summary>

`activity.txt` — Run A: items 2 and 3. Removed item 2 and undid that removal. Run B: items 5 and 6. Removed item 5. A teammate renamed 6 from Lake to Ocean before undo. User pressed undo.

`client.txt` — Run A showed 2 items, toast Restored. Run B showed 2 items, toast Restored. Both clients reported sync complete.

`snapshots.txt` — Server records, fresh read after sync. A before: 2 Hill, 3 Pine. After: 2 Hill, 3 Pine. B before: 5 Bay, 6 Lake. After: 5 Bay, 6 Ocean.

</details>

<details>
<summary>Claude · 238 words · 6.77 s</summary>

**Short answer:** Yes on both runs, as far as these records show. Undo restored the right item, and it didn't erase the teammate's rename.

**Run A (items 2 and 3):**
- Item 2 was removed, then the removal was undone.
- The server before and after are identical: 2 Hill, 3 Pine. Item 2 is back with its original value, and item 3 is untouched.
- The client showed 2 items and a "Restored" toast, which matches the server.

**Run B (items 5 and 6):**
- Item 5 was removed. Before the undo, a teammate renamed item 6 from Lake to Ocean.
- The server before the run was 5 Bay, 6 Lake. After the undo it was 5 Bay, 6 Ocean.
- Item 5 is back as Bay, and the teammate's rename of item 6 to Ocean is still there. The undo didn't revert it to Lake.
- The client showed 2 items and a "Restored" toast, and both clients reported sync complete.

**Caveats:**
- The records are summaries, not event logs. They have no timestamps or operation IDs, so I can't confirm the order of events beyond what `activity.txt` says.
- The Run B "before" snapshot (Lake) predates the rename. I'm relying on the server's fresh read after sync for the final state, and that read shows Ocean.
- I only checked item names and counts. I didn't check other fields, such as position or metadata.

</details>

<details>
<summary>Murch · 105 words · 4.45 s</summary>

**Verified** for these two recorded runs, using the server snapshots as the independent witness.

- **Run A:** a fresh server read shows 2 Hill and 3 Pine after undo, the same as before the removal.
- **Run B:** item 5 is back as Bay, and the teammate's rename of 6 to Ocean is still there. Undo didn't revert it to Lake.

The "Restored" toasts and the sync-complete reports from the clients agree with the server, but I didn't rely on them. This rests only on the supplied text records. I didn't re-run anything, and the records don't show item order or any other concurrent edits.

</details>

<details>
<summary>Claude + brief instruction · 83 words · 4.93 s</summary>

**Verdict (these two runs, local records only):** Yes for both. Undo restored the right item and kept the teammate's work.

- **Run A:** The server shows 2 Hill and 3 Pine before and after, so the undo restored item 2 exactly.
- **Run B:** Item 5 Bay came back, and item 6 stayed "Ocean" (the teammate's rename) instead of reverting to "Lake".

**Gap:** The client logs show only "Restored" toasts and sync complete. To repeat the check, re-read the server state after undo.

</details>

[Results and limitations](claims.md) · [Back to Murch](../README.md)
