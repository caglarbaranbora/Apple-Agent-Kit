# Asset Reading and Export

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.avfoundation.asset-reading-and-export
artifact_type: knowledge
title: Asset Reading and Export
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines reading media properties with AVURLAsset and load(_:), exporting with export(to:as:) and states(updateInterval:) in place of the forms deprecated in iOS 18 and 27, and generating images with AVAssetImageGenerator.
domain: AVFoundation
tags:
  - avassetexportsession
  - avassetimagegenerator
references:
  - https://developer.apple.com/documentation/avfoundation/avasset/init(url:)-42gl8
  - https://developer.apple.com/documentation/avfoundation/loading-media-data-asynchronously
  - https://developer.apple.com/documentation/avfoundation/avassetexportsession/export(to:as:isolation:)
  - https://developer.apple.com/documentation/avfoundation/avassetexportsession/exportasynchronously(completionhandler:)
  - https://developer.apple.com/documentation/avfoundation/avassetexportsession/outputurl
  - https://developer.apple.com/documentation/avfoundation/avassetexportsession/states(updateinterval:)
  - https://developer.apple.com/documentation/avfoundation/avassetexportsession/progress
  - https://developer.apple.com/documentation/avfoundation/avassetexportsession/configureforresumableexport()
  - https://developer.apple.com/documentation/avfoundation/exporting-video-to-alternative-formats
  - https://developer.apple.com/documentation/avfoundation/creating-images-from-a-video-asset
  - https://developer.apple.com/documentation/avfoundation/avassetimagegenerator/copycgimage(at:actualtime:)
  - https://developer.apple.com/documentation/avfoundation/avassetimagegenerator/appliespreferredtracktransform
  - https://developer.apple.com/documentation/avfoundation/avassetimagegenerator/dynamicrangepolicy-swift.property
depends_on: []
related:
  - knowledge.avfoundation.playback
  - knowledge.photos.saving-to-the-library
last_updated: 2026-12-24
```

## Intent

This contract defines how an agent reads a media file's properties, converts it to
another format, and takes still images from it.

## Scope

### Included

-   `AVURLAsset` property loading, `AVAssetExportSession`, `AVAssetImageGenerator`

### Excluded

-   Sample-level `AVAssetReader` and `AVAssetWriter`, compositions, captions
-   Saving an exported file to the photo library — see `saving-to-the-library`

## Rules

### Rule 1

Agents MUST create an asset with `AVURLAsset(url:)`. `AVAsset(url:)` is deprecated
in iOS 18 and macOS 15.

### Rule 2

Agents MUST load properties with `try await asset.load(.duration, .tracks)` and
tracks of one type with `loadTracks(withMediaType:)`. The synchronous properties,
and `loadValuesAsynchronously(forKeys:)`, are deprecated for Swift since iOS 16 and
macOS 13. Agents SHOULD load several properties in one call to batch the requests.

### Rule 3

Agents MUST export with `try await session.export(to:as:)`. It is back-deployed to
iOS 13, so an older deployment target is no reason to avoid it. It replaces:

| Deprecated | Since |
|---|---|
| `exportAsynchronously(completionHandler:)`, `status`, `error` | iOS 18, macOS 15 |
| `outputURL`, `outputFileType`, `progress`, `cancelExport()` | iOS 27, macOS 27 |

Failure is the thrown error; an existing output file is one. To cancel, cancel the `Task` that runs the export.
Apple's article on converting video still shows the older properties.

### Rule 4

Agents MUST read progress from `states(updateInterval:)` (iOS 18, macOS 15), in a
task next to the export; before iOS 18, read `progress`. The deprecation note of `progress` names
`progressStates(updateInterval:)`, which the iOS 27.3 SDK does not contain.

### Rule 5

Agents MUST check that a preset fits the asset and file type before they export,
with `AVAssetExportSession.compatibility(ofExportPreset:with:outputFileType:)`.

### Rule 6

For a long export that must survive an interruption, agents MAY call
`configureForResumableExport()` (iOS 27, macOS 27) just before the export. They MUST
first set `directoryForTemporaryFiles` to an existing directory that only this export
uses, or the call raises an exception, and MUST handle `.notResumable`.

### Rule 7

Agents MUST generate images with `image(at:)`, or `images(for:)` for several times.
`copyCGImage(at:actualTime:)` is deprecated in iOS 18 and macOS 15. Synchronous
generation "blocks the calling thread" and "may even result in a crash."

### Rule 8

Agents SHOULD configure the generator before use:

-   `appliesPreferredTrackTransform = true`: the default is `false`.
-   `maximumSize`: the default is the video's full resolution.
-   Zero time tolerances only when the exact frame matters; they slow generation.
-   `dynamicRangePolicy = .matchSource` (iOS 18) for HDR: it "defaults to forceSDR."

## Compliant Example

```swift
@available(iOS 18, macOS 15, *)
func export(_ asset: AVURLAsset, to output: URL,
            onProgress: @escaping @Sendable (Double) -> Void) async throws {
    let preset = AVAssetExportPresetHighestQuality
    guard await AVAssetExportSession.compatibility(
            ofExportPreset: preset, with: asset, outputFileType: .mov),
          let session = AVAssetExportSession(asset: asset, presetName: preset) else {
        throw ExportError.incompatible
    }
    let states = session.states(updateInterval: 0.5)
    let monitor = Task {
        for await state in states {
            if case .exporting(let progress) = state { onProgress(progress.fractionCompleted) }
        }
    }
    defer { monitor.cancel() }
    try await session.export(to: output, as: .mov)
}
```

## Non-Compliant Example

```swift
let asset = AVAsset(url: url)                   // Rule 1.
let seconds = asset.duration.seconds            // Rule 2: blocks the thread.
session.outputURL = output                      // Rule 3.
session.exportAsynchronously { print(session.status, session.progress) }
```

## Dependencies

None.
