# In-Person Approval and Results

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.age-assurance.in-person-approval-and-results
artifact_type: knowledge
title: In-Person Approval and Results
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines the iOS 27.0 PermissionKit flows for a significant app update -- PermissionFlow to approve on the child's device with the Screen Time passcode, to ask in Messages, or to let the child choose -- what each PermissionResult means for access, and the path before 27.0.
domain: Age Assurance
tags:
  - age-assurance
  - permissionkit
references:
  - https://developer.apple.com/documentation/permissionkit/permissionflow
  - https://developer.apple.com/documentation/permissionkit/permissionresult
  - https://developer.apple.com/documentation/permissionkit/permissionresult/approveinperson(approved:)
  - https://developer.apple.com/documentation/permissionkit/askcenter/asksignificantchangepermission(for:permissionflow:in:)-nm9w
  - https://developer.apple.com/documentation/permissionkit/askcenter/asksignificantchangepermission(for:permissionflow:in:)-85gmn
  - https://developer.apple.com/documentation/permissionkit/permissionbutton/init(question:permissionflow:onpermissionresult:label:)
  - https://developer.apple.com/documentation/permissionkit/askcenter/ask(_:in:)-8ks48
  - https://developer.apple.com/documentation/permissionkit/askcenter
  - https://developer.apple.com/documentation/permissionkit/permissionbutton
depends_on:
  - knowledge.age-assurance.significant-update-consent
related: []
last_updated: 2026-12-25
```

## Intent

This contract defines how a parent approves a significant update on the child's
own device, and what the app learns as soon as the system's prompt closes.

## Scope

### Included

-   `PermissionFlow` and `PermissionResult` (27.0), and the path on 26.x

### Excluded

-   When to ask, blocking, the listener, adults — see `significant-update-consent`

## Rules

### Rule 1

Agents MUST choose the `PermissionFlow` case by where the parent is, and MUST NOT
rebuild the alert or the passcode prompt, which the system shows:

| Case | Apple's definition | Use it when |
|---|---|---|
| `approveInPerson` | "Goes directly to the Approve-in-Person flow, prompting the user for the Screen Time passcode." | The parent is with the child |
| `askToApprove` | "Goes directly to the Messages compose sheet for the “Ask to Approve” flow." | The parent is elsewhere |
| `acknowledgmentAlert` | "Presents the “Ask to Approve / Approve in Person / Cancel” acknowledgment alert first, then routes the user into the chosen path." | The app does not know |

### Rule 2

Agents MUST read the `PermissionResult`, "The user’s resolved action", and open
access for one value only:

| Result | Meaning | Access |
|---|---|---|
| `approveInPerson(approved: true)` | "the user picked an approval answer choice in the response UI". That this is the parent's consent is inferred from the passcode prompt; Apple does not state it | Open; tell the developer that it is an inference |
| `approveInPerson(approved: false)` | "they picked a denial" | Blocked |
| `askToApprove(didSend: true)` | The message was sent; that is not an answer | Blocked |
| `askToApprove(didSend: false)` | Not sent, by its name; Apple does not define `false` | Blocked |
| `cancel` | "The user cancelled the flow." | Blocked |

### Rule 3

Agents MUST keep the `AskCenter.shared.responses(for:)` listener running. After
`didSend: true` the answer comes there: the system "delivers responses back to
your app when parents make their decisions."

### Rule 4

Apple does not document whether an in-person answer also arrives in
`responses(for:)`. Agents MUST say so, MUST NOT make code wait for it there, and
MUST make handling the same answer twice harmless.

### Rule 5

Agents MUST use one of these; both take only a `SignificantAppUpdateTopic` question:

-   `askSignificantChangePermission(for:permissionFlow:in:)` returns the result or
    throws. The `UIViewController` page lists iOS, iPadOS, and visionOS 27.0 (the
    27.3 SDK also declares Mac Catalyst); the `NSWindow` one is for macOS 27.0.
-   SwiftUI `PermissionButton(question:permissionFlow:onPermissionResult:label:)`,
    on those platforms and Mac Catalyst 27.0. The closure gets a `Result`, "once
    per completed interaction"; handle `.failure` too.

### Rule 6

Before 27.0, agents MUST keep `ask(_:in:)` or SwiftUI `PermissionButton(question:label:)`
(26.2). They take no flow and give no result: only the listener reports an answer.

## Compliant Example

```swift
@available(iOS 26.2, *) @MainActor
func requestConsent(_ question: sending PermissionQuestion<SignificantAppUpdateTopic>,
                    from controller: UIViewController) async throws {
    gate.block()   // An error leaves the gate closed; offer a retry.
    gate.pendingID = question.id   // The listener started at launch matches this.
    guard #available(iOS 27.0, *) else {
        return try await AskCenter.shared.ask(question, in: controller)
    }
    switch try await AskCenter.shared.askSignificantChangePermission(
        for: question, permissionFlow: .acknowledgmentAlert, in: controller) {
    case .approveInPerson(approved: true): gate.open()
    case .approveInPerson(approved: false): gate.notice = "This update was declined."
    case .askToApprove(didSend: true): gate.notice = "Waiting for your parent's answer."
    case .askToApprove(didSend: false), .cancel: gate.notice = "Nothing was sent."
    @unknown default: gate.notice = "Try again."   // The gate stays closed.
    }
}
```
The child chooses in the system's alert; 26.x keeps its path. (Rules 1, 2, 5, 6)

## Non-Compliant Example

```swift
let result = try await AskCenter.shared.askSignificantChangePermission(
    for: question, permissionFlow: .askToApprove, in: controller)
if case .askToApprove(didSend: true) = result { gate.open() }
```
Opens access because a message was sent, before a parent answered. (Rules 2, 3)

## Dependencies

-   `knowledge.age-assurance.significant-update-consent`

## References

-   [Apple Developer — PermissionFlow](https://developer.apple.com/documentation/permissionkit/permissionflow)
-   [Apple Developer — PermissionResult](https://developer.apple.com/documentation/permissionkit/permissionresult)
-   [Apple Developer — PermissionResult.approveInPerson(approved:)](https://developer.apple.com/documentation/permissionkit/permissionresult/approveinperson(approved:))
-   [Apple Developer — askSignificantChangePermission(for:permissionFlow:in:), UIViewController](https://developer.apple.com/documentation/permissionkit/askcenter/asksignificantchangepermission(for:permissionflow:in:)-nm9w)
-   [Apple Developer — askSignificantChangePermission(for:permissionFlow:in:), NSWindow](https://developer.apple.com/documentation/permissionkit/askcenter/asksignificantchangepermission(for:permissionflow:in:)-85gmn)
-   [Apple Developer — PermissionButton init(question:permissionFlow:onPermissionResult:label:)](https://developer.apple.com/documentation/permissionkit/permissionbutton/init(question:permissionflow:onpermissionresult:label:))
-   [Apple Developer — ask(_:in:)](https://developer.apple.com/documentation/permissionkit/askcenter/ask(_:in:)-8ks48)
-   [Apple Developer — AskCenter](https://developer.apple.com/documentation/permissionkit/askcenter)
-   [Apple Developer — PermissionButton](https://developer.apple.com/documentation/permissionkit/permissionbutton)
