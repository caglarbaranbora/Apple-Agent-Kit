# App Replacement

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.xcode.app-replacement
artifact_type: knowledge
title: App Replacement
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines how to move existing users from an old app to a new app with a new bundle ID through the App Replacement entitlement — requirements, the identifier list, the one-time offer, and what Apple leaves undocumented.
domain: Xcode
tags:
  - xcode
  - entitlements
  - app-replacement
references:
  - https://developer.apple.com/news/migrate-users-with-app-replacement
  - https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.superseded-application-identifiers
depends_on: []
related:
  - knowledge.xcode.entitlements-capabilities
last_updated: 2026-12-25
```

## Intent

This contract defines how an AI coding agent sets up App Replacement, the
iOS and iPadOS feature that moves people, with their data and settings,
from an old app to a new app with a different bundle ID.

## Scope

### Included

-   Requirements, the entitlement request and the minimum OS version
-   The `com.apple.developer.superseded-application-identifiers` array
-   Accepting, declining, people who are not migrated, and undocumented behaviour

### Excluded

-   General capability, entitlements-file and profile rules — see `entitlements-capabilities`
-   Restore-purchases API mechanics — see `storekit`; carry-over is undocumented (Rule 9)

## Rules

### Rule 1

Agents MUST offer App Replacement when a new iOS or iPadOS app that meets
Rule 2 takes over from an older one, and MUST NOT say that a new bundle ID
rules out a system migration. Plan for 27.2: Apple's news post says
"Starting with iOS 27.2 and iPadOS 27.2", while the entitlement page lists
27.1. Report both; Apple does not explain the difference.

### Rule 2

Agents MUST check both conditions before planning the move: the apps
"must be under the same developer membership, and they must have
substantively the same primary purpose and functionality."

### Rule 3

The team MUST ask Apple for the entitlement: "Submit an App Replacement
Request to get the entitlement." Both cited pages link to the form, which
needs a sign-in. Then add the App Replacement capability to the new app's
target in Signing & Capabilities. Agents MUST NOT build a prompt or invent
an API: the news post says "The app asks", the entitlement page says "the
system gives the person the option", and neither documents any code step.

### Rule 4

Agents MUST set `com.apple.developer.superseded-application-identifiers`
to an array of strings: the identifiers of the older apps, in priority
order, without the new app's own. Write each one in the form of Apple's
example, `com.example.app-v3`, with no Team ID in front.

### Rule 5

Agents MUST choose the order on purpose. The system goes through the list
from the top and makes its offer for "the first enumerated identifier
that matches an app someone has already installed on the device". It follows
that someone with two of the older apps is offered only the higher one.

### Rule 6

Agents MUST treat the offer as a single chance, at the first launch of the
new app: it "is a first-run activity and runs only once." After a decline
the system does not ask again. Ship the entitlement in the first public
version: Apple does not say that a later update reaches existing users.

### Rule 7

Agents MUST tell the team that after an acceptance "the system deletes the
older app once the data and settings migration process completes", and the
new app "takes over the original app’s icon and Home Screen position".
Apple describes no deletion after a decline.

### Rule 8

The new app MUST work without inherited data. The system migrates nothing
for people who decline, run an earlier OS version, or have none of the
listed apps. If they need the old data, the team builds its own transfer.

### Rule 9

Agents MUST NOT promise more than "data and settings". The cited pages
say nothing about purchases, keychain items, permissions, app groups,
iCloud data, or detecting the result: call it undocumented, and test it.

### Rule 10

Before release, the team MUST "test the full replacement and migration
flow internally and/or externally in TestFlight": accept, decline, and,
with several older apps, more than one of them installed.

## Compliant Example

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>com.apple.developer.superseded-application-identifiers</key>
    <array>
        <string>com.example.notes-v3</string>
        <string>com.example.notes-v2</string>
        <string>com.example.notes-v1</string>
    </array>
</dict>
</plist>
```
Three older apps, the most recent one first. (Rules 4, 5)

## Non-Compliant Example

-   ✗ "iOS cannot do this. Update the old app to copy its data into an App Group." The system feature is left out. (Rule 1)
-   ✗ The key holds one string, or lists the new app's own identifier. (Rule 4)
-   ✗ "People who decline can accept at the next launch, and their subscriptions and keychain items move too." The offer runs once, and Apple documents neither transfer. (Rules 6, 9)

## Dependencies

None.

## References

-   [Apple Developer News — Migrate your current users to a new app with App Replacement](https://developer.apple.com/news/migrate-users-with-app-replacement)
-   [Apple Developer — com.apple.developer.superseded-application-identifiers](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.superseded-application-identifiers)
