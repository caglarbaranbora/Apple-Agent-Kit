# SwiftData and Core Data Sync with CloudKit

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.cloudkit.swiftdata-and-core-data-sync
artifact_type: knowledge
title: SwiftData and Core Data Sync with CloudKit
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines automatic iCloud sync for a SwiftData or Core Data store -- capabilities and container selection, turning it off with cloudKitDatabase none, the model features CloudKit rejects, initialising the schema only when the model changes, one syncing container per store, history and remote changes, and duplicates.
domain: CloudKit
tags:
  - cloudkit
  - swiftdata
  - core-data
  - nspersistentcloudkitcontainer
references:
  - https://developer.apple.com/documentation/swiftdata/syncing-model-data-across-a-persons-devices
  - https://developer.apple.com/documentation/swiftdata/modelconfiguration/cloudkitdatabase-swift.struct
  - https://developer.apple.com/documentation/swiftdata/historyobserver
  - https://developer.apple.com/documentation/coredata/creating-a-core-data-model-for-cloudkit
  - https://developer.apple.com/documentation/coredata/nspersistentcloudkitcontainer/initializecloudkitschema(options:)
  - https://developer.apple.com/documentation/coredata/sharing-core-data-objects-between-icloud-users
  - https://developer.apple.com/documentation/technotes/tn3164-debugging-the-synchronization-of-nspersistentcloudkitcontainer
depends_on:
  - knowledge.cloudkit.container-account-and-schema
related:
  - knowledge.cloudkit.cksyncengine-sync
  - knowledge.cloudkit.sharing-records
last_updated: 2026-12-24
```

## Intent

This contract defines what changes when a SwiftData or Core Data store syncs through iCloud.
SwiftData "uses the `NSPersistentCloudKitContainer` class from Core Data", so both follow the same
limits.

## Scope

### Included

-   `ModelConfiguration(cloudKitDatabase:)` and `NSPersistentCloudKitContainer`
-   Model limits, schema initialisation, history, remote changes

### Excluded

-   Defining models and contexts without sync — the `swiftdata` and `core-data` domains
-   Sharing between people — see `sharing-records`

## Rules

### Rule 1

Agents MUST add the iCloud capability with CloudKit and the Background Modes capability with
Remote notifications. With more than one container, name it with `.private("iCloud.…")`; by
default SwiftData "selects the first identifier it finds" in the entitlements. `CloudKitDatabase`
offers only `automatic`, `private(_:)`, and `none`: no public or shared database.

### Rule 2

Agents MUST pass `cloudKitDatabase: .none` when SwiftData must not sync, for example because the
app syncs with `CKSyncEngine`. SwiftData "assumes the presence of those capabilities as an
indication that it handles sync". Do not point it at a container whose schema the app designed:
"specify only containers that SwiftData or Core Data have managed previously."

### Rule 3

Agents MUST remove what CloudKit does not support:

| Feature | Rule |
|---|---|
| Unique constraints (`.unique`, `#Unique`) | Not supported. Expect duplicates: keep the lowest UUID on every device, mark the others, and delete them only after a later successful export and import, in the private store |
| Attributes | Optional, or with a default value. Otherwise the store fails to load with error 134060 (seen at runtime; Apple's pages do not state it) |
| Relationships | "CloudKit requires all relationships to be optional", with an inverse; set it where SwiftData cannot infer it |
| `.deny` delete rule | Not supported |
| Core Data | No `Undefined` or `objectID` attributes, ordered relationships, or relationships across configurations |

### Rule 4

Agents SHOULD run `initializeCloudKitSchema()` in development after each model change, and MUST NOT
run it anywhere else: "Apps must not call it in the production environment or in the normal
development process that doesn’t include model changes." It "also validates the managed object
model", so it reports an unsupported model. For SwiftData, do it through a temporary
`NSPersistentCloudKitContainer` and "Unload the persistent store before creating an instance of
`ModelContainer`". Then deploy the schema and only add to it: "you’re unable to delete model types
or change existing model attributes after you promote a schema to production." When the production
schema lacks an attribute, `NSPersistentCloudKitContainer` "stops synchronization".

### Rule 5

Agents MUST let one container sync a store. When an app and its extension share a store, "consider
having the app in charge of the synchronization"; the extension keeps its data fresh from remote
change notifications.

### Rule 6

Agents MUST NOT promise immediate sync or build a sync now button: "There is no API for apps to
configure the timing for the synchronization." To show imported data in Core Data, set
`NSPersistentHistoryTrackingKey` and `NSPersistentStoreRemoteChangeNotificationPostOptionKey` to
`true`, observe `.NSPersistentStoreRemoteChange`, and merge the relevant history. SwiftData has
`HistoryObserver` for this from iOS 27.0. Do not purge history that is not yet exported; it
triggers a `reset`.

### Rule 7

Agents that mirror the public database (Core Data only,
`NSPersistentCloudKitContainerOptions.databaseScope`) MUST replace deletion with a removal date:
the container "doesn’t automatically synchronize object deletions" there. In CloudKit Console, add
the Queryable index for `recordName`, and Queryable and Sortable for `modifiedAt`, on every record
type including `CDMR`. In production it polls up to once every 24 hours.

## Compliant Example

```swift
@Model final class Trip {
    var id = UUID()                                   // No .unique (Rule 3)
    var name = ""
    @Relationship(deleteRule: .cascade, inverse: \Stop.trip) var stops: [Stop]?
    init(name: String) { self.name = name }
}
@Model final class Stop { var trip: Trip?; init() {} }
let config = ModelConfiguration(cloudKitDatabase: .private("iCloud.com.example.Trips"))
```

## Non-Compliant Example

```swift
@Model final class Trip {
    @Attribute(.unique) var code: String              // .unique; no default value.
    @Relationship(deleteRule: .deny) var stops: [Stop] // Not optional; .deny.
    init(code: String, stops: [Stop]) { self.code = code; self.stops = stops }
}
```

## Dependencies

Depends on `container-account-and-schema` for the capability and deployment.

## References

-   [Apple Developer — Syncing model data across a person’s devices](https://developer.apple.com/documentation/swiftdata/syncing-model-data-across-a-persons-devices)
-   [Apple Developer — Creating a Core Data Model for CloudKit](https://developer.apple.com/documentation/coredata/creating-a-core-data-model-for-cloudkit)
-   [Apple Developer — Sharing Core Data objects between iCloud users](https://developer.apple.com/documentation/coredata/sharing-core-data-objects-between-icloud-users)
-   [Apple Developer — TN3164: Debugging the synchronization of NSPersistentCloudKitContainer](https://developer.apple.com/documentation/technotes/tn3164-debugging-the-synchronization-of-nspersistentcloudkitcontainer)
