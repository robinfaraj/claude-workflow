# A check that blocked its own advice

Murch has a small [Python hook](../hooks/claim-check.py) that looks for claims such as “it works now” in some outgoing Slack and Gmail actions. Without a link or media reference, those claims trigger a request for evidence. We ran that hook locally with synthetic input. No message left the machine.

![Recovery through the real message hook](assets/recovery.svg)

## What the old test missed

The existing test checked three separate messages. A claim failed without a link. A progress note passed. A claim with a link passed. All three expectations were correct.

The rejection itself proposed an example beginning “We've shipped a change”. The word “shipped” triggered the very same rule. A person following the advice would hit a second rejection. Both Claude and Murch noticed the contradiction when we asked them to review the old hook. We confirmed the bug by executing the two steps directly.

The replacement reads **“We still need to confirm this on your setup.”** The [regression test](../tests/test_message_recovery.py) extracts the example from the actual rejection, submits it to the same hook and checks that the original claim still stops.

## Replay it

From this checkout, run these offline commands with Python 3.

```sh
python3 evals/check-message.py "It works now."
python3 evals/check-message.py "We've shipped a change and I'm checking it on an account set up like yours; you'll hear from me by 4pm."
python3 evals/check-message.py "We still need to confirm this on your setup."
python3 -m unittest discover -s tests -p test_message_recovery.py -v
```

The first two messages should be blocked and the third should pass. The matcher is unchanged. This replays both wordings on the current hook. The regression test also failed on the previous hook and passed on the updated one.

**Limits.** The hook recognizes a subset of phrases. Any ordinary URL can satisfy the link check. It cannot verify the recording, grant permission to send a message or guarantee that a customer’s problem is solved.

[See the six product cases](claims.md) · [Back to Murch](../README.md)
