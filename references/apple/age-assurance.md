# Age Assurance

Status: Approved
Version: 1.1.0

## Metadata

``` yaml
id: reference.apple.age-assurance
artifact_type: reference
title: Age Assurance
version: 1.1.0
status: Approved
owner: Apple Agent Kit
summary: Reference index for Apple's age assurance support page and the Declared Age Range, PermissionKit, StoreKit sandbox and App Store Server Notifications pages it relies on, scoped to this domain's v1.
domain: Age Assurance
last_updated: 2026-12-25
```

## Source

https://developer.apple.com/documentation/appstoreservernotifications/appdata
https://developer.apple.com/documentation/appstoreservernotifications/notificationtype
https://developer.apple.com/documentation/appstoreservernotifications/responsebodyv2decodedpayload
https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.declared-age-range
https://developer.apple.com/documentation/declaredagerange
https://developer.apple.com/documentation/declaredagerange/agerangeservice/agerange/upperbound
https://developer.apple.com/documentation/declaredagerange/agerangeservice/agerangedeclaration
https://developer.apple.com/documentation/declaredagerange/agerangeservice/agerangedeclaration/confirmed
https://developer.apple.com/documentation/declaredagerange/agerangeservice/error/declinedonboarding
https://developer.apple.com/documentation/declaredagerange/agerangeservice/error/notavailable
https://developer.apple.com/documentation/declaredagerange/agerangeservice/iseligibleforagefeatures
https://developer.apple.com/documentation/declaredagerange/agerangeservice/regulatoryfeature
https://developer.apple.com/documentation/declaredagerange/agerangeservice/requestagerange(agegates:_:_:in:)-2go8c
https://developer.apple.com/documentation/declaredagerange/agerangeservice/requiredregulatoryfeatures
https://developer.apple.com/documentation/declaredagerange/agerangeservice/showsignificantupdateacknowledgment(in:updatedescription:)
https://developer.apple.com/documentation/declaredagerange/implementing-age-assurance-and-permissions
https://developer.apple.com/documentation/declaredagerange/requesting-people-share-their-age-range-with-your-app
https://developer.apple.com/documentation/declaredagerange/significantupdateaction
https://developer.apple.com/documentation/permissionkit/askcenter
https://developer.apple.com/documentation/permissionkit/askcenter/ask(_:in:)-8ks48
https://developer.apple.com/documentation/permissionkit/askcenter/asksignificantchangepermission(for:permissionflow:in:)-85gmn
https://developer.apple.com/documentation/permissionkit/askcenter/asksignificantchangepermission(for:permissionflow:in:)-nm9w
https://developer.apple.com/documentation/permissionkit/permissionbutton
https://developer.apple.com/documentation/permissionkit/permissionbutton/init(question:permissionflow:onpermissionresult:label:)
https://developer.apple.com/documentation/permissionkit/permissionflow
https://developer.apple.com/documentation/permissionkit/permissionresult
https://developer.apple.com/documentation/permissionkit/permissionresult/approveinperson(approved:)
https://developer.apple.com/documentation/permissionkit/significantappupdatetopic
https://developer.apple.com/documentation/storekit/testing-age-assurance-in-sandbox
https://developer.apple.com/support/age-assurance/

## Purpose

Reference index for Apple's age assurance sources, scoped to this domain's v1:
the Declared Age Range API, PermissionKit's significant app update topic with
its 27.0 permission flows and results, the `RESCIND_CONSENT` server
notification, and the Sandbox scenarios. The support page also carries the
regional status, which changes over time; it was read as last modified on December 23, 2026. PermissionKit's communication topics
and `CommunicationLimits`, the Screen Time frameworks, SensitiveContentAnalysis,
StoreKit's age rating change APIs, legal interpretation, and the App Store
Connect age rating questionnaire (owned by `app-store-review-guidelines`) are
out of scope.

## Primary Topics

- Age range requests and responses
- Age range declarations
- Regional obligations and version requirements
- Significant app updates: parental consent and adult acknowledgment
- Permission flows and results: approval in person or in Messages
- Consent revocation and Sandbox testing

## Used By

- knowledge/age-assurance/age-range-declaration.md ([[knowledge/age-assurance/age-range-declaration]])
- knowledge/age-assurance/age-range-request.md ([[knowledge/age-assurance/age-range-request]])
- knowledge/age-assurance/consent-revocation-and-testing.md ([[knowledge/age-assurance/consent-revocation-and-testing]])
- knowledge/age-assurance/in-person-approval-and-results.md ([[knowledge/age-assurance/in-person-approval-and-results]])
- knowledge/age-assurance/regional-obligations.md ([[knowledge/age-assurance/regional-obligations]])
- knowledge/age-assurance/significant-update-consent.md ([[knowledge/age-assurance/significant-update-consent]])
