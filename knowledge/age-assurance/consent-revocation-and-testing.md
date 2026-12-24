# Consent Revocation and Testing

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.age-assurance.consent-revocation-and-testing
artifact_type: knowledge
title: Consent Revocation and Testing
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines how a server handles RESCIND_CONSENT -- App Store Server Notifications V2, the appData payload, restricting access at once while Apple prevents the app from launching -- and how to test age ranges, significant changes and revocation in the Sandbox environment.
domain: Age Assurance
tags:
  - age-assurance
  - rescind-consent
  - app-store-server-notifications
  - sandbox
references:
  - https://developer.apple.com/documentation/appstoreservernotifications/notificationtype
  - https://developer.apple.com/documentation/appstoreservernotifications/appdata
  - https://developer.apple.com/documentation/appstoreservernotifications/responsebodyv2decodedpayload
  - https://developer.apple.com/documentation/storekit/testing-age-assurance-in-sandbox
  - https://developer.apple.com/documentation/declaredagerange/requesting-people-share-their-age-range-with-your-app
  - https://developer.apple.com/support/age-assurance/
depends_on: []
related:
  - knowledge.age-assurance.significant-update-consent
  - knowledge.age-assurance.age-range-declaration
last_updated: 2026-12-24
```

## Intent

This contract defines what happens after consent: a parent or guardian can
withdraw it, the developer's server learns about that, and the Sandbox
environment lets a developer test it with the other age scenarios.

## Scope

### Included

-   The `RESCIND_CONSENT` notification and its payload
-   Sandbox scenarios for age ranges, significant changes, and revocation

### Excluded

-   Asking for consent — see `significant-update-consent`
-   Setting up the server endpoint and verifying its JWS data — not covered

## Rules

### Rule 1

Agents MUST handle withdrawal on the server: "Monitor for consent withdrawal by
implementing App Store Server Notifications V2 to receive `RESCIND_CONSENT`
`notificationType` notifications." It means "the parent or guardian has
withdrawn consent for a child’s app usage."

### Rule 2

Agents MUST restrict access when it arrives: "immediately restrict the child’s
access to capabilities that require parental or guardian consent and update
your app’s state accordingly."

### Rule 3

Agents MUST NOT depend on code in the app to react to the withdrawal. "When a
parent or guardian revokes consent for their child to access an app, Apple will
prevent the app from launching." That does not replace Rule 2, which covers the
developer's own state.

### Rule 4

Agents MUST read this notification from `appData`, not `data`. `appData` "is
present in the payload when the `notificationType` is `RESCIND_CONSENT`", and
the payload "can contain only one of the following five fields", so a handler
that requires `data` drops it. `appData.appAppleId` "isn’t present in the
sandbox environment."

### Rule 5

Agents MUST have the implementation verified "in the sandbox environment before
deploying to production", on iOS or iPadOS 26.2 or later with Developer Mode on:
Settings > Developer > Sandbox Apple Account > Manage > Age Assurance. The
bounds are inclusive:

| Test case | Lower | Upper | Declaration | PermissionKit response |
|---|---|---|---|---|
| Under 13, change approved | — | 12 | `confirmed` | `approve` |
| 13–15, change approved | 13 | 15 | `confirmed` | `approve` |
| 16–17, change declined | 16 | 17 | `confirmed` | `decline` |
| 18+, not confirmed, change not applicable | 18 | — | `selfDeclared` | `AskError.notAvailable` |
| 18+, confirmed, change not applicable | 18 | — | `confirmed` | `AskError.notAvailable` |
| 18+, confirmed, change applicable | 18 | — | `confirmed` | `AskError.notAvailable` |

The cases for people under 18 return `confirmed` "In iOS 26.5 and later".

### Rule 6

Agents MUST test withdrawal separately: in the same Manage screen, select Revoke
App Consent, enter the app's bundle ID, and tap Revoke Consent. With V2
notifications enabled, "your server receives a `RESCIND_CONSENT`
`notificationType`." Check `bundleId` and `environment` in `appData`.

## Compliant Example

```javascript
// payload: the verified, decoded responseBodyV2DecodedPayload
if (payload.notificationType === "RESCIND_CONSENT") {
  const { bundleId, environment, signedAppTransactionInfo } = payload.appData;
  await restrictAccess({ bundleId, environment, signedAppTransactionInfo });
}
```
Reads `appData` and restricts access on arrival. (Rules 1, 2, 4)

## Non-Compliant Example

```javascript
if (payload.notificationType === "RESCIND_CONSENT") {
  scheduleReview(payload.data.bundleId);   // Throws: there is no `data`.
}
```
Reads the wrong object (Rule 4). Even with `appData`, it would put off the
restriction until a review (Rule 2).

## Dependencies

None.

## References

-   [Apple Developer — notificationType](https://developer.apple.com/documentation/appstoreservernotifications/notificationtype)
-   [Apple Developer — appData](https://developer.apple.com/documentation/appstoreservernotifications/appdata)
-   [Apple Developer — responseBodyV2DecodedPayload](https://developer.apple.com/documentation/appstoreservernotifications/responsebodyv2decodedpayload)
-   [Apple Developer — Testing age assurance in sandbox](https://developer.apple.com/documentation/storekit/testing-age-assurance-in-sandbox)
-   [Apple Developer — Requesting people’s age range information in your app](https://developer.apple.com/documentation/declaredagerange/requesting-people-share-their-age-range-with-your-app)
-   [Apple Developer Support — Age assurance frameworks and updates](https://developer.apple.com/support/age-assurance/)
