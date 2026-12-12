# Visual craft (Postel app shell)

- New shell tokens: shell `#f4f4f2`, panel white, ink primary buttons, violet (`brand`) only for counts, selection and focus; hairlines, not shadows; 13px UI text; `PageHeader` 44px bar with "Title / context" and actions on the right.
- One primary (ink) button per view; secondary actions outline. Touch targets ≥ 40px on phones.
- Charts: accent at ~60% with full on hover, labels that match the tiles, hairline tooltips, axis start/end dates.
- Phone: controls wrap to their own row; no clipped labels; tiles 2×2.
- New UI borrows its shapes from the surface it sits beside; it never invents its own. Before styling, grep the neighbouring components for radius, padding, gap and text size, and copy them. Postel's tiers are: main cards `rounded-[14px]`, card header strip `min-h-10 px-4 py-2 text-xs`, card body `px-4 sm:px-5 pt-4 pb-4`; secondary panels (e.g. "Why this post") `rounded-[10px] px-3.5 py-3 text-xs`, with a 13px medium heading; list rows `rounded-[7px] px-2.5 py-2`; stacked cards `gap-4`. A secondary thing must not look like a second main card. The brand guide's `rounded-lg` is outdated for the new shell.
- A placeholder or wait state that turns into a real card uses that card's exact shell, including controls that change its height (e.g. platform tabs, shown at rest with `inert`). Verify by measuring edges in screenshots of both states: same pixel, or it jumps.
