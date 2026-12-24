---
name: cloudkit
description: CloudKit rules. Use when setting up an iCloud container or schema, saving CKRecords, handling CKError, syncing with CKSyncEngine, syncing SwiftData or Core Data through iCloud, or sharing with CKShare.
id: skill.cloudkit.foundations
title: CloudKit — Foundations
version: 1.0.0
status: Approved
artifact_type: skill
domain: CloudKit
routes: [knowledge.cloudkit.container-account-and-schema, knowledge.cloudkit.record-operations-and-errors, knowledge.cloudkit.cksyncengine-sync, knowledge.cloudkit.swiftdata-and-core-data-sync, knowledge.cloudkit.sharing-records]
related: [skill.swiftdata.foundations, skill.core-data.foundations]
last_updated: 2026-12-24
---

# CloudKit — Foundations Skill

## Purpose

Route iCloud sync and sharing tasks to the minimum required CloudKit Knowledge
Contracts. v1 scope is containers, accounts and schemas, direct record
operations, `CKSyncEngine`, automatic sync for SwiftData and Core Data stores,
and `CKShare`.

## Routing

Load only the contracts relevant to the task. All paths relative to
`../../knowledge/cloudkit/`, from this file's directory.

-   Adding the iCloud capability or a container, choosing the public, private, or shared database, checking accountStatus or CKAccountChanged, deploying a schema, sync that works in debug but not in TestFlight -> container-account-and-schema.md
-   Saving, fetching, or querying CKRecord values, save policies, handling CKError (serverRecordChanged, limitExceeded, partialFailure, retryAfterSeconds), encryptedValues -> record-operations-and-errors.md
-   Choosing or using CKSyncEngine, its state serialization, events, pending changes, batches, account changes -> cksyncengine-sync.md
-   Syncing a SwiftData or Core Data store with iCloud, ModelConfiguration(cloudKitDatabase:), NSPersistentCloudKitContainer, initializeCloudKitSchema, remote changes, duplicates -> swiftdata-and-core-data-sync.md
-   Sharing records with other people, CKShare, UICloudSharingController, CKShareTransferRepresentation, accepting an invitation -> sharing-records.md

Never load more than the contracts relevant to the specific question.

## Stop Conditions

Stop and report if the requested topic has no matching Knowledge Contract in
knowledge/cloudkit/ — do not guess or fall back to general knowledge.

-   Hand-written CKSubscription and change token fetches (CKFetchRecordZoneChangesOperation) — Deferred
-   A custom sharing UI, access requests, and one-time share URLs — Deferred
-   CloudKit Web Services and CloudKit JS — Excluded
-   iCloud Documents and NSUbiquitousKeyValueStore — Deferred
-   Defining @Model classes, a ModelContainer, or queries without sync — owned by `swiftdata`
-   Defining NSManagedObject models, a persistent container, or fetches without sync — owned by `core-data`
-   Registering for push notifications — owned by `usernotifications`
-   Scheduling background work — owned by `backgroundtasks`
