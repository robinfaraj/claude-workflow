# Names for the concepts

What professionals call the ideas in this standard, so a brief, a review or a founder's note can name one in a word. Each points to the rule it backs. **These are lenses, not a checklist:** name one only where it changes a decision. Running down this list as moves to add is how `/design-moments-of-delight` produced an overdone widget (0.6.0).

## Waiting and speed (sections 1–2)
- **Perceived performance**: how fast it feels, which is what users judge. Fix real speed first.
- **Response-time limits** (Nielsen: 0.1 s, 1 s, 10 s) and the **Doherty threshold** (feedback within 400 ms): the table in section 2.
- **Optimistic UI**: show the result before the server confirms, roll back on failure. Only for actions that almost never fail.
- **Skeleton screen**: a placeholder in the final layout. Static, never for waits under 200 ms.
- **Labor illusion** (Buell & Norton) and **operational transparency**: showing the work makes a wait feel worth it, but only when the work is real and the result is good. A fake checklist backfires.
- **Psychology of waiting** (Maister): occupied time feels shorter than empty time, and uncertain waits feel longer than known ones. Fill a wait with the real material being worked on (details pass, item 4).
- **Anticipatory work**: start before the user asks. Instagram uploads while you pick a filter.

## The first session
- **Aha moment / magic moment**: the point where the user feels the product works for them. Design the first session to reach it, on their own data.
- **Time to value (TTV)** and **activation**: how long until that moment, and the action that predicts they stay. Measure both.
- **FTUE / first-run experience**, **progressive onboarding**: teach in place at the moment of need, not with a tour up front.
- **Progressive profiling** and **adaptive onboarding**: ask only what's needed now, and branch by who they are (beginner, self-taught, expert).
- **Empty state**: the first screen of every feature. It says what will appear and gives one action.

## Behaviour and decisions
- **Fogg behaviour model** (B = MAP): an action happens when motivation, ability and a prompt meet. Raise ability (fewer steps) before pushing motivation.
- **Hook model** (Eyal): trigger, action, variable reward, investment. Only with a real reward behind it.
- **Choice architecture**, **default effect** (nudge): the suggested option is preselected and labelled. Most people keep defaults, so defaults must be right.
- **Anchoring**: the first number shown pulls answers toward it. Show the user's own figure as "what you paid", never as a suggestion.
- **Loss aversion**, **framing**: "£160 a week going to ads under your line" lands harder than "you could save". Use it only when it's true.
- **Commitment and consistency**, **IKEA effect**, **endowed progress**: people value what they've invested in and finish what feels started. Count real progress only.
- **Cognitive load**, **progressive disclosure**, **choice overload**: one question at a time, detail on demand.
- **Social proof**, **reciprocity**: real numbers and real customers only. Never invented testimonials.
- **Scenario elicitation** (risk questionnaires such as Wealthfront and Schwab): people can't state a threshold but can react to a concrete case. Ask "would you switch off this ad?", not "what is your kill line?".

## Feel and delight
- **Microinteractions** (Saffer): trigger, rules, feedback, loops. The small units where craft shows.
- **Emotional design** (Norman): visceral, behavioural, reflective. Looks right, works right, means something.
- **Kano model**: basics, performance, delighters. Delighters only after the basics are right.
- **Peak-end rule**: the best moment and the last moment are remembered. Design both on purpose.
- **Goal gradient**, **Zeigarnik effect**: visible progress pulls people to finish.
- **Game feel / juice**: response, weight and timing borrowed from games. Use it sparingly and for purpose (section 5b).
- **Character-led UI** (Duolingo, Finch): a mascot or agent asks the question in its own voice, on the screen where you answer.
- **Conversation design**: turn-taking, quick replies, streaming text, one question per turn.

## Structure (laws in `/review-until-polished`)
Jakob, Hick, Fitts, Miller, Tesler, Doherty, Peak-end, Goal gradient, Von Restorff, Postel, and the aesthetic-usability effect: people forgive a beautiful product more, so craft is not optional.
