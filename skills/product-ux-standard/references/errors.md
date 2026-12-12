# Errors

"Try again" alone is not an error state. In order:

1. Retry silently first (backoff + jitter, ~3 attempts; honor `Retry-After`). The user sees nothing.
2. If older data exists, keep it and add the quiet "Couldn't refresh · showing … from HH:MM" note.
3. Say whose fault and what to do, in one calm sentence, inline where the content was (never a modal):
   - Ours (5xx): "Analytics didn't load. This is on our end, and we've been notified." Only say "notified" when it's true: report it (Sentry, tagged with the same short error ID the server logged). Then: Try again · "Tell us what happened" (opens the in-app feedback form prefilled with the error ID, type Bug) · a copyable "Error ID abc123". The user asked for this pattern: we know, we're on it, and you can reach us.
   - Offline: "You're offline. This page loads when you're back." No button; refetch on `online`.
   - Expired token: one primary button that fixes it ("Reconnect X"). That is not homework; only the user can do it.
   - Third party down / rate-limited: no retry button (clicking won't help): "X hasn't answered since Oct 24. Postel keeps trying; numbers are from then."
   - Partial failure: show everything that loaded; flag only the failed part; label totals that exclude it ("X only").
4. Tone: calm, specific, no "Oops", no exclamation marks. "We" is fine when it's our fault and we're acting on it ("we've been notified"). One message per failure; never explain the same problem twice on a page.
5. Status and error notes are muted text where the content would be (Linear: "don't compete for attention you haven't earned"). Colour only when the user must act (reconnect). An indicator appears only when something is actually wrong, never by default.
6. Every error screen has a way out (Vercel: "no dead ends"); optimistic updates roll back or offer Undo on failure.
