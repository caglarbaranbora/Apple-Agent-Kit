# CloudKit Record Operations and Errors

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.cloudkit.record-operations-and-errors
artifact_type: knowledge
title: CloudKit Record Operations and Errors
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines saving and fetching CKRecord values directly -- per-record results, save policies and change tags, merging into the server record on a conflict, retryAfterSeconds, splitting on limitExceeded, reading partial failures in atomic zones, encryptedValues, and recovering from an encrypted data reset.
domain: CloudKit
tags:
  - cloudkit
  - ckrecord
  - ckerror
references:
  - https://developer.apple.com/documentation/cloudkit/ckdatabase/modifyrecords(saving:deleting:savepolicy:atomically:)
  - https://developer.apple.com/documentation/cloudkit/ckmodifyrecordsoperation/recordsavepolicy/ifserverrecordunchanged
  - https://developer.apple.com/documentation/cloudkit/ckmodifyrecordsoperation/recordsavepolicy/changedkeys
  - https://developer.apple.com/documentation/cloudkit/ckrecord
  - https://developer.apple.com/documentation/cloudkit/ckerror/code/serverrecordchanged
  - https://developer.apple.com/documentation/cloudkit/ckerror/code/limitexceeded
  - https://developer.apple.com/documentation/cloudkit/ckerror/code/batchrequestfailed
  - https://developer.apple.com/documentation/technotes/tn3162-understanding-cloudkit-throttles
  - https://developer.apple.com/documentation/cloudkit/encrypting-user-data
  - https://developer.apple.com/documentation/cloudkit/ckrecordzone/encryptionscope-swift.property
depends_on: []
related:
  - knowledge.cloudkit.container-account-and-schema
  - knowledge.cloudkit.cksyncengine-sync
last_updated: 2026-12-24
```

## Intent

This contract defines direct record work with `CKDatabase`: what a save checks, where errors
appear, and which of them the app must resolve itself.

## Scope

### Included

-   The async `CKDatabase` methods (iOS 15.0), save policies, change tags
-   Conflicts, throttles, limits, partial failures, encryption, data resets

### Excluded

-   Scheduled sync — see `cksyncengine-sync`, whose batch limit is lower
-   Subscriptions and change token fetches — not covered

## Rules

### Rule 1

Agents MUST read the per-record results of `records(for:)`, `records(matching:)`, and
`modifyRecords`; no thrown error does not mean that every record succeeded. `modifyRecords` throws
for one bad record only "when `atomically` is `true`", the default, and "Atomic changes are only
applicable in record zones that have the `atomic` capability."

### Rule 2

Agents MUST keep the default save policy, `.ifServerRecordUnchanged`, for data that more than one
device can edit. `.changedKeys` and `.allKeys` each carry the warning "This policy doesn’t compare
record change tags", so choosing one to silence a conflict overwrites the other device's change.
Resolve `serverRecordChanged` by merging into `serverRecord` and saving that record: "Merging into
either of the other two copies of the record results in another conflict error because those
records have the old record change tag." An app that stores its own models must also store the
output of `encodeSystemFields(with:)`, which holds "the record ID and the change tag", and rebuild
the `CKRecord` from it.

### Rule 3

Agents MUST wait `retryAfterSeconds` before a retry whenever an error carries it, and back off
exponentially on `zoneBusy`. A server throttle arrives as `serviceUnavailable`, so handling only the rate limit code misses it.

### Rule 4

Agents MUST handle `limitExceeded` in code instead of trusting a fixed batch size: "The server can
change its limits at any time". The guidelines are "400 items (records or shares) per operation"
and "2 MB per request (not counting asset sizes)"; on the error, "split the operation in half and
try both requests again." One record holds at most 1 MB, not counting assets.

### Rule 5

Agents MUST look past `batchRequestFailed` in a partial failure. It marks the innocent records of
an atomic batch: "Check the other per-item errors" for any other code, "Handle those errors, and
then retry all items in the operation."

### Rule 6

Agents SHOULD put sensitive values in `encryptedValues`, and decide before the field exists:
"You can’t convert existing unencrypted fields in the CloudKit schema." Encrypted fields cannot be
indexed, so keep them out of predicates and sort descriptors, and the public database does not
support them. "CloudKit encrypts `CKAsset` by default", so never put one in `encryptedValues`; `CKRecord.Reference` is never encrypted. A
zone's `encryptionScope` (iOS 26.0) "can only be modified before zone creation", and `perZone`
zones do not work with older OS versions and allow only zone-wide shares.

### Rule 7

Agents MUST check `zoneNotFound` for `CKErrorUserDidResetEncryptedDataKey`. If it is set, delete
the zones, recreate them, and "Upload the locally cached data from the device to those zones." For
`userDeletedZone`, do the opposite: "prompt for the user’s confirmation to purge the associated
local records or zones."

## Compliant Example

```swift
func save(_ record: CKRecord, in database: CKDatabase) async throws {
    do {
        _ = try await database.modifyRecords(saving: [record], deleting: [])
            .saveResults[record.recordID]?.get()       // Per-record error.
    } catch let error as CKError {
        let failure = error.partialErrorsByItemID?[record.recordID] as? CKError ?? error
        guard failure.code == .serverRecordChanged,
              let server = failure.serverRecord else { throw failure }
        merge(from: record, into: server)
        try await save(server, in: database)           // Newest change tag.
    }
}
```

## Non-Compliant Example

```swift
_ = try await database.modifyRecords(saving: records, deleting: [],
                                     savePolicy: .allKeys, atomically: false)
showSavedMessage()
```
Overwrites newer server data (Rule 2) and ignores every failed record (Rule 1).

## Dependencies

None.

## References

-   [Apple Developer — modifyRecords(saving:deleting:savePolicy:atomically:)](https://developer.apple.com/documentation/cloudkit/ckdatabase/modifyrecords(saving:deleting:savepolicy:atomically:))
-   [Apple Developer — ifServerRecordUnchanged](https://developer.apple.com/documentation/cloudkit/ckmodifyrecordsoperation/recordsavepolicy/ifserverrecordunchanged)
-   [Apple Developer — CKRecord](https://developer.apple.com/documentation/cloudkit/ckrecord)
-   [Apple Developer — serverRecordChanged](https://developer.apple.com/documentation/cloudkit/ckerror/code/serverrecordchanged)
-   [Apple Developer — limitExceeded](https://developer.apple.com/documentation/cloudkit/ckerror/code/limitexceeded)
-   [Apple Developer — TN3162: Understanding CloudKit throttles](https://developer.apple.com/documentation/technotes/tn3162-understanding-cloudkit-throttles)
-   [Apple Developer — Encrypting User Data](https://developer.apple.com/documentation/cloudkit/encrypting-user-data)
