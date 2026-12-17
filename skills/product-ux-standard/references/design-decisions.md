# Design decisions

Use an example only when it helps choose between plausible alternatives. The product’s own components, accessibility requirements and customer evidence take priority.

## What should hold attention?

[Linear softened its sidebar](https://linear.app/now/behind-the-latest-design-refresh) because it kept attracting attention after navigation was complete. In an editor, compare the open document with its surrounding controls. Can the reader find their place immediately?

In a queue where people switch items constantly, that same sidebar may be the primary workspace. Keep active, unread and focused items easy to distinguish. Check legibility in both states.

## What if someone changes direction?

[Apple’s interface demos](https://developer.apple.com/videos/play/wwdc2018/803/) let people redirect a gesture mid-transition. Try reversing a sheet before it settles. A sheet that jumps to its endpoint first can look fine in both screenshots and still feel broken.

Keep the visual response separate from committed work. Dismissing a progress sheet may leave an upload running. Tell the person where to find it again. With reduced motion, preserve the same controls and focus destination.

## Is this worth celebrating?

[Duolingo gave streak milestones their own animation](https://blog.duolingo.com/streak-milestone-design-animation/). A first successful publish might deserve a moment like that. A routine autosave usually deserves a quiet confirmation. Check that the milestone actually happened and that returning to the screen won’t replay it.

## How can a teammate see the same thing?

[Vercel anchors feedback in a working preview](https://vercel.com/blog/making-live-reviews-a-reality-enhanced-preview-experience). When the problem appears only on a narrow screen after a declined payment, give the reviewer the starting state, width and action to reproduce it. Use a disposable fixture. If sharing is restricted, keep the preview local and give the reproduction steps. A preview is evidence only for the version it runs.
