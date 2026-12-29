# Visitor notifications

The [notification automation](../examples/notify_postcard.yaml) handles
recognized, unidentified, image-only and video-only visits. Replace the account,
feeder, `backyard` entities and `notify.mobile_app_your_phone` placeholders before enabling it.
The example does not identify, collect or share a postcard.

It listens only for version 1 live events for the chosen account and feeder.
Before building a notification it calls `birdbuddy.get_postcard_details` with
the original IDs. The response includes private temporary links, so the automation
disables saved traces. A failed read skips that alert. Later runs can continue.

Names come only from recognized `species`, not suggestions or confidence
scores. An empty list becomes **Unidentified visitor**. Multiple species names
are joined. The message counts every image and video. A matching image slot supplies an authenticated
`/api/image_proxy/` path without a token or signed Bird Buddy link. Your phone
needs access to HA. Slots rotate, so a delayed download can show a later
visitor. With no matching available slot or preview, the alert is text only.

The stable event ID is passed as the notification `tag`, allowing clients that
support replacement tags to replace repeated notifications for the same visit.
This is not an exactly-once guarantee or a durable record of external effects.
Event delivery can repeat after a crash. Consumers that require strict
application-level deduplication must persist event IDs, rather than media URLs.

The queue is finite: 20 running/queued actions, with warning-level overflow.
Queued runs are not durable across automation reloads or restarts. Review automation status
and logs if notifications are missing; increasing the queue is not a persistence
mechanism. Historical `birdbuddy_postcard_backfill` events are intentionally
excluded. See [durable intake](durable-intake.md) for integration delivery limits
and [local archiving](local-archive.md) for storing all media separately.
