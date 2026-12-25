# Live Activities on Mac

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.widgetkit.live-activities-on-mac
artifact_type: knowledge
title: Live Activities on Mac
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines how a native Mac app or a Mac Catalyst app starts its own Live Activity with ActivityKit from version 27.3, which ActivityKit symbols stay unavailable on macOS, and how this differs from an iPhone Live Activity shown on a paired Mac.
domain: WidgetKit
tags:
  - activitykit
  - live-activities
references:
  - https://developer.apple.com/documentation/activitykit
  - https://developer.apple.com/documentation/activitykit/activity
  - https://developer.apple.com/documentation/activitykit/activityauthorizationinfo
  - https://developer.apple.com/documentation/activitykit/activitystyle
  - https://developer.apple.com/documentation/activitykit/activity/request(attributes:content:pushtype:)
  - https://developer.apple.com/documentation/activitykit/activity/request(attributes:content:pushtype:style:)
  - https://developer.apple.com/documentation/activitykit/activity/request(attributes:content:pushtype:style:alertconfiguration:start:)
  - https://developer.apple.com/documentation/activitykit/deprecated-symbols
  - https://developer.apple.com/documentation/activitykit/displaying-live-data-with-live-activities
  - https://developer.apple.com/documentation/activitykit/creating-custom-views-for-live-activities
  - https://developer.apple.com/documentation/widgetkit/activityconfiguration
  - https://developer.apple.com/documentation/bundleresources/information-property-list/nssupportsliveactivities
  - https://developer.apple.com/documentation/updates/activitykit
  - https://developer.apple.com/design/human-interface-guidelines/live-activities
  - https://developer.apple.com/videos/play/tech-talks/111467/
depends_on: []
related:
  - knowledge.widgetkit.widget-declaration-and-families
last_updated: 2026-12-25
```

## Intent

A native Mac app can start its own Live Activity with ActivityKit from macOS 27.3, with no iPhone app involved. This contract defines what differs on the Mac: availability, the symbols that do not exist there, the difference from an iPhone's Live Activity shown on a Mac, the setup, and the fallback before 27.3.

## Scope

### Included

-   Availability of ActivityKit and `ActivityConfiguration` on native macOS and Mac Catalyst, and the symbols that are unavailable there
-   The app's own Live Activity versus one that arrives from a paired iPhone or iPad
-   Widget extension, `NSSupportsLiveActivities`, presentations in the Dynamic Island and the menu bar, fallback before 27.3

### Excluded

-   General Live Activities rules (duration limits, content size, stale dates, relevance, push updates, layout design, and everything about iPhone, iPad, Apple Watch and CarPlay) — not covered by this kit; widget declaration and bundling — see `widget-declaration-and-families`

## Rules

### Rule 1

Agents MUST answer that a native Mac app can start its own Live Activity from **macOS 27.3**, and a Mac Catalyst app from **Mac Catalyst 27.3**. Those are the versions Apple lists for `Activity`, `ActivityAuthorizationInfo`, `ActivityStyle`, `request(attributes:content:pushType:)`, `request(attributes:content:pushType:style:)` and WidgetKit's `ActivityConfiguration`. Apple's guide says "Live Activities are available on iPhone, iPad, and the Mac", and its talk is about how to "drive Live Activities from your Mac app". Agents MUST NOT say that ActivityKit is for iOS only or that the Mac can only show an iPhone's Live Activity.

### Rule 2

Agents MUST take the minimum version from the symbol, not from the framework overview. The ActivityKit overview page lists Mac Catalyst 16.1, but the pages of the symbols in Rule 1 list Mac Catalyst 27.3, and the compiler enforces 27.3. When the deployment target is lower, guard the app's calls with `#available(macOS 27.3, *)` (`macCatalyst 27.3` for Catalyst), mark the `ActivityAttributes` type and the Live Activity's `Widget` with `@available(macOS 27.3, *)`, and add the `Widget` to the `WidgetBundle` inside `if #available`.

### Rule 3

Agents MUST use the `ActivityContent` methods in Mac code. The older symbols that Apple deprecated in iOS 16.2, and the scheduled request with `startDate:` deprecated in iOS 26.0, never came to the Mac: using them is a compile error on macOS and Mac Catalyst, not a deprecation warning. Code shared with an iPhone app can fail to build for this reason.

| Unavailable on macOS | Use |
|---|---|
| `request(attributes:contentState:pushType:)`; scheduled: `request(…alertConfiguration:startDate:)` | `request(attributes:content:pushType:)`; `request(…alertConfiguration:start:)` |
| `update(using:)`, `update(using:alertConfiguration:)` | `update(_:)`, `update(_:alertConfiguration:)` |
| `end(using:dismissalPolicy:)` | `end(_:dismissalPolicy:)` |
| `contentState`, `contentStateUpdates` | `content`, `contentUpdates` |

### Rule 4

Agents MUST tell apart the two ways a Live Activity reaches the Mac, and ask which one is meant if it is unclear.
-   **From a paired iPhone or iPad.** The iOS app owns it, and no Mac code is needed: "Live Activities that start on iPhone or iPad automatically appear in the Menu bar of a paired Mac". Clicking it "launches iPhone Mirroring to display your app." Apple's update notes date this June 2025, before the Mac had its own API.
-   **From the Mac app.** The Mac app calls `Activity.request` itself on macOS 27.3 or later, and also updates and ends the activity. An app that already has an iOS Live Activity needs no port: "Universal applications with existing Live Activities will work on the Mac with no code change" (Apple's Mac talk), unless it uses the symbols in Rule 3.

### Rule 5

Agents MUST give the Mac app a widget extension that declares the Live Activity with `ActivityConfiguration`: "The code that describes the user interface of your Live Activity is part of your app’s widget extension." Agents SHOULD also set `NSSupportsLiveActivities` to `YES` in the Mac app's `Info.plist`, because Apple's setup steps include it, but MUST say that the key's own page lists only iOS and iPadOS 16.1, so Apple does not document whether macOS needs it. Test the start on a Mac with macOS 27.3.

### Rule 6

Agents MUST fill both closures of `ActivityConfiguration`: "you must support all presentations". Agents MUST NOT say that a Mac has no Dynamic Island. Apple's Mac talk says "On a Mac with Dynamic Island, Live Activities blend in seamlessly into the top edge of the device. On other devices and displays, they are shown in the menu bar." The `content` closure supplies the expanded view in the menu bar; `dynamicIsland` supplies the compact, minimal and Dynamic Island expanded views. The Human Interface Guidelines' "Use the provided iOS dimensions." is about an iPhone's or iPad's activity on a paired Mac; no cited page gives sizes for a Mac app's own activity. Apple does not describe what `ActivityStyle.transient` does on a Mac, so use the default or `.standard` there.

### Rule 7

Agents MUST check `ActivityAuthorizationInfo().areActivitiesEnabled`, handle the error that `request` throws, and start the activity while the app is in the foreground: "you can only start a Live Activity while the app is in the foreground, unless you adopt App Intents and start the Live Activity using a `LiveActivityIntent`." Scheduled and push starts are the other routes. The talk also names background tasks and user agents on the Mac, without details: test those. Before macOS 27.3, or when the activity cannot start, the app MUST show the same status in its own interface, such as its window or a menu bar item. Agents SHOULD end the activity with a short dismissal time when the task ends, because the guidelines, writing about an iPhone's or iPad's activity, say that an ended one stays in the Mac menu bar "for up to four hours".

## Compliant Example

```swift
import ActivityKit
import SwiftUI
import WidgetKit

@available(macOS 27.3, *) // Shared by the Mac app and its widget extension.
struct RenderAttributes: ActivityAttributes {
    struct ContentState: Codable, Hashable { var percent: Int }
    let projectName: String
}

@MainActor
final class RenderStatus { // Mac app target; its deployment target is macOS 14.
    private(set) var showsInAppProgress = false
    func start(projectName: String) {
        showsInAppProgress = true // The fallback stays unless the Live Activity starts.
        guard #available(macOS 27.3, *), ActivityAuthorizationInfo().areActivitiesEnabled else { return }
        do {
            let content = ActivityContent(state: RenderAttributes.ContentState(percent: 0), staleDate: nil)
            _ = try Activity.request(attributes: RenderAttributes(projectName: projectName), content: content)
            showsInAppProgress = false
        } catch { print("Live Activity did not start: \(error)") }
    }
}

@available(macOS 27.3, *)
struct RenderLiveActivity: Widget { // Widget extension target, listed in its WidgetBundle.
    var body: some WidgetConfiguration {
        ActivityConfiguration(for: RenderAttributes.self) { context in
            Text("\(context.attributes.projectName): \(context.state.percent)%")
        } dynamicIsland: { context in
            DynamicIsland { DynamicIslandExpandedRegion(.center) { Text(context.attributes.projectName) } }
            compactLeading: { Image(systemName: "film") }
            compactTrailing: { Text("\(context.state.percent)%") }
            minimal: { Image(systemName: "film") }
        }
    }
}
```

## Non-Compliant Example

```swift
#if os(iOS) // Wrong: assumes that ActivityKit is for iPhone only (Rule 1).
startLiveActivity()
#endif
// Wrong: does not compile for macOS, and has no check, fallback or error handling (Rules 2, 3, 7).
let activity = try! Activity.request(attributes: attributes, contentState: state)
```

## Dependencies

None.
