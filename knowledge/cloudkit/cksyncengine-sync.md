# CKSyncEngine Sync

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.cloudkit.cksyncengine-sync
artifact_type: knowledge
title: CKSyncEngine Sync
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines syncing an app's own local store with CKSyncEngine (iOS 17.0) -- when to choose it over NSPersistentCloudKitContainer, required capabilities, persisting every state serialization, building scoped batches of at most 250 records, the errors the engine does not handle, account changes that clear pending work, and zone deletion reasons.
domain: CloudKit
tags:
  - cloudkit
  - cksyncengine
  - sync
references:
  - https://developer.apple.com/documentation/cloudkit/deciding-whether-cloudkit-is-right-for-your-app
  - https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5
  - https://developer.apple.com/documentation/cloudkit/cksyncenginedelegate-1q7g8
  - https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5/event/stateupdate
  - https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5/event/accountchange
  - https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5/event/accountchange/changetype-swift.enum/switchaccounts(previoususer:currentuser:)
  - https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5/event/accountchange/changetype-swift.enum/signin(currentuser:)
  - https://developer.apple.com/documentation/cloudkit/ckdatabase/databasechange/deletion/reason-swift.enum/encrypteddatareset
  - https://developer.apple.com/documentation/cloudkit/ckdatabase/databasechange/deletion/reason-swift.enum/purged
depends_on:
  - knowledge.cloudkit.record-operations-and-errors
related:
  - knowledge.cloudkit.swiftdata-and-core-data-sync
  - knowledge.cloudkit.container-account-and-schema
last_updated: 2026-12-24
```

## Intent

This contract defines what the app still owes `CKSyncEngine`. The engine schedules sync; the app
owns the local data, the saved state, and the conflicts.

## Scope

### Included

-   Choosing the engine; setup on iOS 17.0, macOS 14.0, and watchOS 10.0
-   State, events, pending changes, batches, account changes, zone deletions

### Excluded

-   Resolving one conflict — see `record-operations-and-errors`
-   Subscriptions and background scheduling — the engine creates its own

## Rules

### Rule 1

Agents MUST match the API to the storage. Apple prefers `NSPersistentCloudKitContainer` "If you
don’t require granular control over how and when your data syncs, or your app already uses
`NSPersistentContainer`". Use `CKSyncEngine` when the app keeps its own store, only with the
private and shared databases: "Don’t use `CKSyncEngine` to sync your app’s public database."

### Rule 2

Agents MUST enable CloudKit and the Remote notifications background mode, then create one engine
per database "early in your app’s launch process". Do not wait for an account: "you can initialize
your `CKSyncEngine` at any time, regardless of account status."

### Rule 3

Agents MUST save the serialization of every `.stateUpdate` event, together with the changes
fetched before it, and pass the latest one at the next launch: "The sync engine does not persist
this state to disk". `nil` is only for the first initialization.

### Rule 4

Agents MUST queue a new zone with `state.add(pendingDatabaseChanges: [.saveZone(zone)])` before
its records, register each local edit with `state.add(pendingRecordZoneChanges:)`, and filter the
pending changes by `context.options.scope` before they build a batch: "Returning changes outside
that scope causes the send to fail with `invalidArguments`." The type is `Scope`; the `zoneIDs`
property in one Apple snippet is not in the API reference.

### Rule 5

Agents MUST keep a batch within 250 records, "saves plus deletes combined", not the 400 that Apple
gives for a direct operation. `init(pendingChanges:recordProvider:)` "stops once the batch is
full"; `init(recordsToSave:recordIDsToDelete:atomicByZone:)` does not.

### Rule 6

Agents MUST NOT write retry code for network, throttle, `zoneBusy`, or account errors, which the
engine retries. They MUST handle the rest in `failedRecordSaves`: "if you try to save a record and
get a `CKError.Code.serverRecordChanged`, you need to handle that error yourself", then add the
pending save again. Never call `fetchChanges(_:)` or `sendChanges(_:)` "from within
`handleEvent(_:syncEngine:)`"; keep them for explicit requests such as pull to refresh.

### Rule 7

Agents MUST handle each `.accountChange` type. For `.signOut` and `.switchAccounts`, "You should
delete any locally-stored data for the previous account", so one person's data never reaches
another account. For `.signIn`, keep local data separate, merge it, delete it, or ask. The engine
"clears any pending database or record zone changes that you may have added"; add changes again
only for data that you merge.

### Rule 8

Agents MUST read the `reason` of each deletion in `fetchedDatabaseChanges`. `.purged` means "the
user wanted all data deleted, including locally-cached data". For `.encryptedDataReset`, keep the
local data: "To minimize data loss, consider re-uploading locally-cached data to the server."

## Compliant Example

```swift
func handleEvent(_ event: CKSyncEngine.Event, syncEngine: CKSyncEngine) async {
    switch event {
    case .stateUpdate(let update): store.save(update.stateSerialization)
    case .accountChange(let change): store.handle(change.changeType)
    case .fetchedDatabaseChanges(let changes): store.apply(changes)
    case .fetchedRecordZoneChanges(let changes): store.apply(changes)
    case .sentRecordZoneChanges(let sent): store.apply(sent, engine: syncEngine)
    default: break
    }
}

func nextRecordZoneChangeBatch(
    _ context: CKSyncEngine.SendChangesContext, syncEngine: CKSyncEngine
) async -> CKSyncEngine.RecordZoneChangeBatch? {
    let scope = context.options.scope
    let changes = syncEngine.state.pendingRecordZoneChanges.filter { scope.contains($0) }
    return await .init(pendingChanges: changes) { self.store.record(for: $0) }
}
```

## Non-Compliant Example

```swift
let batch = CKSyncEngine.RecordZoneChangeBatch(recordsToSave: Array(records.prefix(400)))
```
Exceeds 250 records and fails with `limitExceeded` (Rule 5).

## Dependencies

Depends on `record-operations-and-errors` for conflicts and system fields.

## References

-   [Apple Developer — Deciding whether CloudKit is right for your app](https://developer.apple.com/documentation/cloudkit/deciding-whether-cloudkit-is-right-for-your-app)
-   [Apple Developer — CKSyncEngine](https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5)
-   [Apple Developer — CKSyncEngineDelegate](https://developer.apple.com/documentation/cloudkit/cksyncenginedelegate-1q7g8)
