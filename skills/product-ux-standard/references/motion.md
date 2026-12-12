# Motion

Small, fast, purposeful; never decoration. Linear-level smoothness, not celebration.

- Animate only `transform` and `opacity` (no layout properties, never `transition: all`). 150–300ms, ease-out. Interruptible.
- Selection indicators move rather than jump (a single underline that slides to the picked tab).
- Data changes ease: chart bars scale (`scaleY`, origin bottom) to their new heights when switching metric; lines fade in.
- New content fades in once (`fade-in-0 animate-in duration-200`, the app's tailwindcss-animate utilities) when it first lands; refreshes don't re-animate, they only dim.
- Status text fades between states (key the element by its text).
- No count-ups, confetti, bouncing or staggered entrance choreography on routine screens; save celebration for real milestones.
- Every animation and transition has `motion-reduce:animate-none` / `motion-reduce:transition-none`.
- Verify motion with a mid-transition screenshot (~100ms after the trigger), not just the end state.
