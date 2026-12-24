---
name: core-data
description: Core Data rules. Use when defining NSManagedObject models, setting up NSPersistentContainer, saving or deleting with NSManagedObjectContext, querying with NSFetchRequest or @FetchRequest, or choosing delete rules.
id: skill.core-data.foundations
title: Core Data — Foundations
version: 1.0.2
status: Approved
artifact_type: skill
domain: Core Data
routes: [knowledge.core-data.model-definition, knowledge.core-data.persistent-container-setup, knowledge.core-data.managed-object-context-crud, knowledge.core-data.fetching-with-nsfetchrequest, knowledge.core-data.relationships-and-delete-rules]
related: []
last_updated: 2026-12-24
---

# Core Data — Foundations Skill

## Purpose

Route Core Data implementation tasks to the minimum required Core Data
Knowledge Contracts. v1 scope is subclassing `NSManagedObject` and choosing
an `.xcdatamodeld` Codegen mode with `@NSManaged` properties, standing up
and loading an `NSPersistentContainer`, performing CRUD through an
`NSManagedObjectContext` with basic thread confinement and a basic
parent-child context relationship, fetching with `NSFetchRequest`/
`@FetchRequest`, and `NSDeleteRule`/inverse-relationship referential
integrity -- not CloudKit sync, not migration, not
`NSFetchedResultsController`, not advanced multi-context concurrency, and
not SwiftData interop.

## Routing

Load only the contracts relevant to the task. All paths relative to
`../../knowledge/core-data/`, from this file's directory.

-   Subclassing `NSManagedObject`; choosing a Codegen mode (Class
    Definition/Category+Extension/Manual-None); declaring `@NSManaged`
    attribute or relationship properties; or asking what Xcode's generated
    code does and doesn't synthesize -> model-definition.md
-   Constructing `NSPersistentContainer(name:)`; calling
    `loadPersistentStores(completionHandler:)` and handling its error;
    reading `viewContext`; configuring a store via
    `NSPersistentStoreDescription`/`persistentStoreDescriptions`; or
    injecting a context with `.environment(\.managedObjectContext, ...)`
    -> persistent-container-setup.md
-   Inserting via `NSEntityDescription.insertNewObject(forEntityName:into:)`
    or a generated `init(context:)`; calling `delete(_:)`/`save()`;
    checking `hasChanges`; wrapping work in `perform(_:)`/
    `performAndWait(_:)`; or setting up a basic parent-child context via
    `parent` -> managed-object-context-crud.md
-   Building an `NSFetchRequest<T>` with a `predicate`/`sortDescriptors`;
    calling `context.fetch(_:)`; or declaring `@FetchRequest` in a SwiftUI
    view -> fetching-with-nsfetchrequest.md
-   Choosing an `NSDeleteRule` value (`.cascadeDeleteRule`/
    `.nullifyDeleteRule`/`.denyDeleteRule`/`.noActionDeleteRule`);
    reasoning about what happens to related objects on delete; or
    diagnosing a relationship missing its `inverseRelationship` ->
    relationships-and-delete-rules.md

Never load more than the contracts relevant to the specific question.

## Stop Conditions

Stop and report if the requested topic has no matching Knowledge Contract
in knowledge/core-data/ — do not guess or fall back to general knowledge.

-   `NSPersistentCloudKitContainer`/CloudKit sync — owned by `cloudkit`
-   Lightweight and mapping-model migration (`NSMigrationManager`,
    versioned/mapping models) — Deferred
-   `NSFetchedResultsController` — Deferred; do not fabricate its behavior
    from `fetching-with-nsfetchrequest`
-   Multi-context concurrency beyond one parent-child relationship — Deferred
-   SwiftData interop or migration (`@Model`, `ModelContainer`,
    `ModelContext`) — owned by `swiftdata`; do not answer SwiftData questions
    from Core Data contracts or fabricate a shared API surface
