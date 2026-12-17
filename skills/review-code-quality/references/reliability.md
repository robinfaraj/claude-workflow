# Reliability decisions

Start with the failure that could affect this project. Prefer a guarantee the system already provides. The examples below suggest questions to investigate within the scope of the review.

## The response was lost. Did the write happen?

[Stripe accepts an idempotency key](https://stripe.com/blog/idempotency) so a caller can retry the same payment after a connection failure without charging twice. The important distinction is between repeating a request and making a second purchase.

Trace where the operation gets its identity and where the service enforces it. A disabled button only covers one client. If the receiver offers no guarantee, find a way to reconcile the original outcome before recommending a retry.

With authorized local tests, simulate losing the reply after a successful write. Observe the stored result after retrying. Then try a second intentional action with identical inputs. It must still be possible. Never exercise this with real payments.

## How far can one bad change travel?

[Cloudflare stages configuration changes](https://blog.cloudflare.com/code-orange-fail-small-complete/) and uses health signals to stop or reverse a bad rollout. Identify an early observable failure and what can still be undone at that point.

For a small service, an existing preview and a known-good prior build may be enough. For a data migration, restoring the old executable can leave it unable to read new records. Check compatibility on disposable data before treating rollback as a recovery plan. Surface gaps in the review. Deployment requires separate authorization.
