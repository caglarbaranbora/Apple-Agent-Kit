# CloudKit Container, Account, and Schema

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.cloudkit.container-account-and-schema
artifact_type: knowledge
title: CloudKit Container, Account, and Schema
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines the setup every CloudKit app needs -- the iCloud capability and a permanent container, what the public, private and shared databases allow with and without an account, reacting to every CKAccountStatus and to CKAccountChanged, and deploying an additive-only schema to production before release.
domain: CloudKit
tags:
  - cloudkit
  - icloud
  - account-status
  - schema
  - deployment
references:
  - https://developer.apple.com/documentation/cloudkit/enabling-cloudkit-in-your-app
  - https://developer.apple.com/documentation/cloudkit/ckcontainer
  - https://developer.apple.com/documentation/cloudkit/ckcontainer/accountstatus(completionhandler:)
  - https://developer.apple.com/documentation/cloudkit/ckaccountstatus/temporarilyunavailable
  - https://developer.apple.com/documentation/cloudkit/ckaccountstatus/restricted
  - https://developer.apple.com/documentation/foundation/nsnotification/name-swift.struct/ckaccountchanged
  - https://developer.apple.com/documentation/cloudkit/deploying-an-icloud-container-s-schema
  - https://developer.apple.com/documentation/cloudkit/inspecting-and-editing-an-icloud-container-s-schema
  - https://developer.apple.com/documentation/technotes/tn3164-debugging-the-synchronization-of-nspersistentcloudkitcontainer
depends_on: []
related:
  - knowledge.cloudkit.record-operations-and-errors
  - knowledge.cloudkit.swiftdata-and-core-data-sync
last_updated: 2026-12-24
```

## Intent

This contract defines the setup that every CloudKit app shares, whichever API it syncs with: the
container, the databases, the account, and the schema.

## Scope

### Included

-   Capability, container, and database choice
-   `CKAccountStatus` and `CKAccountChanged`
-   Development and production environments, schema deployment, query indexes

### Excluded

-   Saving and fetching records — see `record-operations-and-errors`
-   Creating a schema from a SwiftData or Core Data model — see `swiftdata-and-core-data-sync`

## Rules

### Rule 1

Agents MUST treat the container identifier as permanent: "Once you’ve created a container, you
can’t delete or rename it." Turning on CloudKit in the iCloud capability also "creates an iCloud
container and adds the Push Notifications capability."

### Rule 2

Agents MUST choose the database by who reads and who writes:

| Database | Without an iCloud account | Holds |
|---|---|---|
| Public | Fetch and query, no writes | Data for all users of the app |
| Private | No access | The current user's data; custom zones |
| Shared | No access | Records that other users share with this user |

### Rule 3

Agents MUST check `accountStatus()` "before accessing the private database", and MUST handle all
five cases, not only `.noAccount`: `.restricted` is due to "Parental Controls or Mobile Device
Management", so asking the person to sign in does not help. `.temporarilyUnavailable` (iOS 15.0)
is not a sign-out: "Don’t delete any cached data and don’t enqueue any CloudKit operations after
receipt of this account status." Wait for `CKAccountChanged` to report `.available`.

### Rule 4

Agents MUST observe `CKAccountChanged` and call `accountStatus()` again. The app must "Create an
instance of `CKContainer` to receive this notification", which arrives on "an arbitrary queue".
Keep the app usable without an account.

### Rule 5

Agents MUST deploy the schema in CloudKit Console before release. "Apps in the App Store can
access only the production environment", and an App Store or TestFlight build that does not sync
while the debug build does is "most likely because you haven’t deployed your CloudKit schema to
the production environment." Repeat it for every release that adds a type or a field.

### Rule 6

Agents MUST plan production changes as deployed additions. A save creates a new type or field only
in development; in production, "The production server generates errors". Also, "you can’t delete
record types or fields that are already in production." Add the indexes that queries need, such as
a `QUERYABLE` index on `recordName` "to enable searching for records by type".

### Rule 7

Agents MUST have the production environment tested on a device: "Simulator works only with the
development environment." The `com.apple.developer.icloud-container-environment` entitlement
selects it.

## Compliant Example

```swift
func updateSyncState(for container: CKContainer) async throws {
    switch try await container.accountStatus() {
    case .available: startSync()
    case .temporarilyUnavailable: pauseSync()          // Keep the cache.
    case .noAccount: showLocalMode(suggestSignIn: true)
    case .restricted: showLocalMode(suggestSignIn: false)
    case .couldNotDetermine: pauseSync()
    @unknown default: pauseSync()
    }
}
```
Call it at launch and on every `CKAccountChanged`. (Rules 3, 4)

## Non-Compliant Example

```swift
if try await CKContainer.default().accountStatus() != .available {
    try store.deleteAllCachedRecords()
}
```
Also deletes the cache for `.temporarilyUnavailable` (Rule 3).

## Dependencies

None.

## References

-   [Apple Developer — Enabling CloudKit in Your App](https://developer.apple.com/documentation/cloudkit/enabling-cloudkit-in-your-app)
-   [Apple Developer — CKContainer](https://developer.apple.com/documentation/cloudkit/ckcontainer)
-   [Apple Developer — accountStatus(completionHandler:)](https://developer.apple.com/documentation/cloudkit/ckcontainer/accountstatus(completionhandler:))
-   [Apple Developer — CKAccountStatus.temporarilyUnavailable](https://developer.apple.com/documentation/cloudkit/ckaccountstatus/temporarilyunavailable)
-   [Apple Developer — CKAccountStatus.restricted](https://developer.apple.com/documentation/cloudkit/ckaccountstatus/restricted)
-   [Apple Developer — CKAccountChanged](https://developer.apple.com/documentation/foundation/nsnotification/name-swift.struct/ckaccountchanged)
-   [Apple Developer — Deploying an iCloud Container’s Schema](https://developer.apple.com/documentation/cloudkit/deploying-an-icloud-container-s-schema)
-   [Apple Developer — Inspecting and Editing an iCloud Container’s Schema](https://developer.apple.com/documentation/cloudkit/inspecting-and-editing-an-icloud-container-s-schema)
-   [Apple Developer — TN3164: Debugging the synchronization of NSPersistentCloudKitContainer](https://developer.apple.com/documentation/technotes/tn3164-debugging-the-synchronization-of-nspersistentcloudkitcontainer)
