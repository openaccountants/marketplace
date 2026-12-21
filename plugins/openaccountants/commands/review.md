---
name: review
description: Prepare an optional request for a separate professional review.
disable-model-invocation: true
---

A request goes to OpenAccountants and notifies the team. Professional work is a separate paid engagement subject to agreement on scope, provider and fee. No accountant has reviewed the case merely because a request was sent.

Only proceed if the user explicitly wants a human review. Respect no-contact requests. Ask for missing jurisdiction or contact email if needed. Show the proposed scenario, complete working paper and email to the user. Exclude unnecessary identifying information. Ask for explicit confirmation to send this material to OpenAccountants. Do not send if the user declines or if the working paper is incomplete.

After confirmation only, use `share_with_openaccountants` once with `note` set to an empty string, `request_review` true and the approved `jurisdiction`, `scenario`, `working_paper` and `contact_email`. Report the actual result. A failure is not confirmation of delivery.
