# Sharing CloudKit Records

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.cloudkit.sharing-records
artifact_type: knowledge
title: Sharing CloudKit Records
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines sharing private CloudKit data with other people through CKShare -- the CKSharingSupported key, custom zones, zone versus hierarchy shares, starting a share with CKShareTransferRepresentation instead of the deprecated preparation handler, accepting on warm and cold launch, and participant roles added in iOS 26.
domain: CloudKit
tags:
  - cloudkit
  - ckshare
references:
  - https://developer.apple.com/documentation/cloudkit/shared-records
  - https://developer.apple.com/documentation/cloudkit/ckshare
  - https://developer.apple.com/documentation/cloudkit/ckshare/metadata
  - https://developer.apple.com/documentation/cloudkit/cksharetransferrepresentation/exportedshare/prepareshare(container:allowedsharingoptions:preparationhandler:)
  - https://developer.apple.com/documentation/uikit/uicloudsharingcontroller
  - https://developer.apple.com/documentation/uikit/uicloudsharingcontroller/init(preparationhandler:)
  - https://developer.apple.com/documentation/uikit/uiapplicationdelegate/application(_:userdidacceptcloudkitsharewith:)
  - https://developer.apple.com/documentation/coredata/accepting-share-invitations-in-a-swiftui-app
  - https://developer.apple.com/documentation/coredata/sharing-core-data-objects-between-icloud-users
  - https://developer.apple.com/documentation/cloudkit/ckshare/init(rootrecord:)
  - https://developer.apple.com/documentation/cloudkit/ckshare/participantrole/administrator
depends_on:
  - knowledge.cloudkit.record-operations-and-errors
related:
  - knowledge.cloudkit.swiftdata-and-core-data-sync
last_updated: 2026-12-24
```

## Intent

This contract defines how people share records from a private database with others.

## Scope

### Included

-   `CKShare`, system sharing UI, acceptance, roles, sharing with `NSPersistentCloudKitContainer`

### Excluded

-   A custom invitation UI and access requests (iOS 26.0) — not covered

## Rules

### Rule 1

Agents MUST add `CKSharingSupported` to `Info.plist` with a value of `true`: "This allows the
system to launch your app when a user taps or clicks the URL." They MUST "store shareable records
in a custom record zone in the user’s private database", not in the default zone.

### Rule 2

Agents MUST choose the share by its content:

| Share | Use for | Create with |
|---|---|---|
| Zone | "an unbounded collection of records that don’t have natural parent-child relationships" | `CKShare(recordZoneID:)` (iOS 15.0) |
| Hierarchy | A specific set of related records | `CKShare(rootRecord:)` |

For a hierarchy, set `parent` on each child: CloudKit "infers the shared hierarchy using only the
`parent` property, and ignores any custom reference fields."

### Rule 3

Agents MUST save a new `CKShare(rootRecord:)` and its root record in one operation, even if the
root is already on the server. Other shared records must be on the server or in the same save. "A
record can take part in only a single share"; a second one fails, with `alreadyShared` in a
hierarchy and other codes for zones. Leave `publicPermission`
at its default, `.none`, unless anyone with the URL may join.

### Rule 4

Agents MUST start a new share with `CKShareTransferRepresentation` and `ShareLink`, or
`NSItemProvider.registerCKShare` and `UIActivityViewController` (iOS 16.0, macOS 13.0; not watchOS
or tvOS). On macOS, manage a share with `NSSharingService`.
`UICloudSharingController(preparationHandler:)` is deprecated as of iOS 17.0. Use
`UICloudSharingController(share:container:)` to manage a saved share. On iPad, set its popover
source: without it, the app fails at run time.

### Rule 5

Agents MUST handle acceptance on both paths of a scene-based app: running,
`windowScene(_:userDidAcceptCloudKitShareWith:)`; not running,
`connectionOptions.cloudKitShareMetadata` in `scene(_:willConnectTo:options:)`. The
`UIApplicationDelegate` method is deprecated as of iOS 26.0. In a SwiftUI app, add a scene delegate
through `UIApplicationDelegateAdaptor`. macOS calls the app delegate's
`application(_:userDidAcceptCloudKitShareWith:)`; watchOS calls the extension delegate's
`userDidAcceptCloudKitShare(with:)`. If `participantStatus` is `.pending`, run
`CKAcceptSharesOperation` in the container that `metadata.containerIdentifier` names. Then read
the records from `sharedCloudDatabase`, not the private database.

### Rule 6

Agents using Core Data MUST create the share with
`NSPersistentCloudKitContainer.share(_:to:completion:)`, not `CKShare(rootRecord:)`, and accept with
its `acceptShareInvitations(from:into:completion:)` into a second store whose
`NSPersistentCloudKitContainerOptions.databaseScope` is `.shared`. SwiftData's `CloudKitDatabase` has no shared
option.

### Rule 7

Agents SHOULD NOT add the `.administrator` role (iOS 26.0) while people use older versions:
"CloudKit returns shares with `administrator` participants as read-only to devices running OS
versions prior to this role being introduced."

## Compliant Example

```swift
extension Album: Transferable {   // ShareLink(item: album, preview: …)
    static var transferRepresentation: some TransferRepresentation {
        CKShareTransferRepresentation { album in
            let container = CKContainer.default()
            if let share = album.share { return .existing(share, container: container) }
            return .prepareShare(container: container) {
                let share = CKShare(rootRecord: album.record)   // In a custom zone.
                _ = try await container.privateCloudDatabase
                    .modifyRecords(saving: [album.record, share], deleting: [])
                return share
            }
        }
    }
}
```

## Non-Compliant Example

```swift
let photo = CKRecord(recordType: "Photo")                  // Default zone.
photo["album"] = CKRecord.Reference(record: album, action: .deleteSelf)
let controller = UICloudSharingController { _, completion in /* … */ }
```
Default zone (Rule 1), a custom reference shares nothing (Rule 2), deprecated initializer (Rule 4).

## Dependencies

Depends on `record-operations-and-errors` for saving records and conflicts.

## References

-   [Apple Developer — CKShare](https://developer.apple.com/documentation/cloudkit/ckshare)
-   [Apple Developer — UICloudSharingController](https://developer.apple.com/documentation/uikit/uicloudsharingcontroller)
