# CloudKit

Status: Approved
Version: 1.0.0

## Metadata

``` yaml
id: reference.apple.cloudkit
artifact_type: reference
title: CloudKit
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Reference index for Apple's CloudKit documentation and the SwiftData, Core Data, UIKit and technote pages about iCloud sync and sharing, scoped to this domain's v1.
domain: CloudKit
last_updated: 2026-12-24
```

## Source

https://developer.apple.com/documentation/cloudkit/ckaccountstatus/restricted
https://developer.apple.com/documentation/cloudkit/ckaccountstatus/temporarilyunavailable
https://developer.apple.com/documentation/cloudkit/ckcontainer
https://developer.apple.com/documentation/cloudkit/ckcontainer/accountstatus(completionhandler:)
https://developer.apple.com/documentation/cloudkit/ckdatabase/databasechange/deletion/reason-swift.enum/encrypteddatareset
https://developer.apple.com/documentation/cloudkit/ckdatabase/databasechange/deletion/reason-swift.enum/purged
https://developer.apple.com/documentation/cloudkit/ckdatabase/modifyrecords(saving:deleting:savepolicy:atomically:)
https://developer.apple.com/documentation/cloudkit/ckerror/code/batchrequestfailed
https://developer.apple.com/documentation/cloudkit/ckerror/code/limitexceeded
https://developer.apple.com/documentation/cloudkit/ckerror/code/serverrecordchanged
https://developer.apple.com/documentation/cloudkit/ckmodifyrecordsoperation/recordsavepolicy/changedkeys
https://developer.apple.com/documentation/cloudkit/ckmodifyrecordsoperation/recordsavepolicy/ifserverrecordunchanged
https://developer.apple.com/documentation/cloudkit/ckrecord
https://developer.apple.com/documentation/cloudkit/ckrecordzone/encryptionscope-swift.property
https://developer.apple.com/documentation/cloudkit/ckshare
https://developer.apple.com/documentation/cloudkit/ckshare/init(rootrecord:)
https://developer.apple.com/documentation/cloudkit/ckshare/metadata
https://developer.apple.com/documentation/cloudkit/ckshare/participantrole/administrator
https://developer.apple.com/documentation/cloudkit/cksharetransferrepresentation/exportedshare/prepareshare(container:allowedsharingoptions:preparationhandler:)
https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5
https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5/event/accountchange
https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5/event/accountchange/changetype-swift.enum/signin(currentuser:)
https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5/event/accountchange/changetype-swift.enum/switchaccounts(previoususer:currentuser:)
https://developer.apple.com/documentation/cloudkit/cksyncengine-5sie5/event/stateupdate
https://developer.apple.com/documentation/cloudkit/cksyncenginedelegate-1q7g8
https://developer.apple.com/documentation/cloudkit/deciding-whether-cloudkit-is-right-for-your-app
https://developer.apple.com/documentation/cloudkit/deploying-an-icloud-container-s-schema
https://developer.apple.com/documentation/cloudkit/enabling-cloudkit-in-your-app
https://developer.apple.com/documentation/cloudkit/encrypting-user-data
https://developer.apple.com/documentation/cloudkit/inspecting-and-editing-an-icloud-container-s-schema
https://developer.apple.com/documentation/cloudkit/shared-records
https://developer.apple.com/documentation/coredata/accepting-share-invitations-in-a-swiftui-app
https://developer.apple.com/documentation/coredata/creating-a-core-data-model-for-cloudkit
https://developer.apple.com/documentation/coredata/nspersistentcloudkitcontainer/initializecloudkitschema(options:)
https://developer.apple.com/documentation/coredata/sharing-core-data-objects-between-icloud-users
https://developer.apple.com/documentation/foundation/nsnotification/name-swift.struct/ckaccountchanged
https://developer.apple.com/documentation/swiftdata/historyobserver
https://developer.apple.com/documentation/swiftdata/modelconfiguration/cloudkitdatabase-swift.struct
https://developer.apple.com/documentation/swiftdata/syncing-model-data-across-a-persons-devices
https://developer.apple.com/documentation/technotes/tn3162-understanding-cloudkit-throttles
https://developer.apple.com/documentation/technotes/tn3164-debugging-the-synchronization-of-nspersistentcloudkitcontainer
https://developer.apple.com/documentation/uikit/uiapplicationdelegate/application(_:userdidacceptcloudkitsharewith:)
https://developer.apple.com/documentation/uikit/uicloudsharingcontroller
https://developer.apple.com/documentation/uikit/uicloudsharingcontroller/init(preparationhandler:)

## Purpose

Reference index for Apple's CloudKit sources, scoped to this domain's v1:
containers, accounts and schemas, direct record operations, `CKSyncEngine`,
automatic sync for SwiftData and Core Data stores, and `CKShare`. Defining models
and contexts without sync is owned by `swiftdata` and `core-data`. Hand-written
subscriptions and change token fetches, custom sharing UI and access requests,
CloudKit Web Services and CloudKit JS, iCloud Documents, and key-value storage are
out of scope.

## Primary Topics

- Containers, databases, account status, and schema deployment
- Record operations, save policies, errors, and encrypted fields
- `CKSyncEngine` state, events, batches, and account changes
- SwiftData and Core Data sync through `NSPersistentCloudKitContainer`
- Sharing records, accepting shares, and participant roles

## Used By

- knowledge/cloudkit/cksyncengine-sync.md ([[knowledge/cloudkit/cksyncengine-sync]])
- knowledge/cloudkit/container-account-and-schema.md ([[knowledge/cloudkit/container-account-and-schema]])
- knowledge/cloudkit/record-operations-and-errors.md ([[knowledge/cloudkit/record-operations-and-errors]])
- knowledge/cloudkit/sharing-records.md ([[knowledge/cloudkit/sharing-records]])
- knowledge/cloudkit/swiftdata-and-core-data-sync.md ([[knowledge/cloudkit/swiftdata-and-core-data-sync]])
