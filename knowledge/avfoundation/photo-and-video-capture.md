# Photo and Video Capture

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.avfoundation.photo-and-video-capture
artifact_type: knowledge
title: Photo and Video Capture
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines taking photos with AVCapturePhotoOutput -- one settings object per shot, codecs, maxPhotoDimensions, quality prioritization, delegate lifetime, deferred delivery (iOS 17) -- and recording movies with AVCaptureMovieFileOutput.
domain: AVFoundation
tags:
  - avcapturephotooutput
  - avcapturemoviefileoutput
references:
  - https://developer.apple.com/documentation/avfoundation/avcapturephotosettings
  - https://developer.apple.com/documentation/avfoundation/avcapturephotooutput
  - https://developer.apple.com/documentation/avfoundation/avcapturephotooutput/availablephotocodectypes
  - https://developer.apple.com/documentation/avfoundation/avcapturephotooutput/maxphotodimensions
  - https://developer.apple.com/documentation/avfoundation/avcapturephotosettings/maxphotodimensions
  - https://developer.apple.com/documentation/avfoundation/avcapturephotooutput/ishighresolutioncaptureenabled
  - https://developer.apple.com/documentation/avfoundation/avcapturephotooutput/maxphotoqualityprioritization
  - https://developer.apple.com/documentation/avfoundation/tracking-photo-capture-progress
  - https://developer.apple.com/documentation/avfoundation/avcapturephotocapturedelegate/photooutput(_:didfinishcapturingdeferredphotoproxy:error:)
  - https://developer.apple.com/videos/play/wwdc2023/10105/
  - https://developer.apple.com/documentation/avfoundation/avcapturefileoutput/startrecording(to:recordingdelegate:)
  - https://developer.apple.com/documentation/avfoundation/avcapturefileoutput/pauserecording()
  - https://developer.apple.com/documentation/avfoundation/avcapturefileoutputrecordingdelegate/fileoutput(_:didfinishrecordingto:from:error:)
depends_on:
  - knowledge.avfoundation.capture-authorization-and-session
related:
  - knowledge.photos.saving-to-the-library
last_updated: 2026-12-24
```

## Intent

This contract defines how an agent requests photos and movies, and gets results.

## Scope

### Included

-   Photo settings, delegates, deferred delivery, and movie recording to a file

### Excluded

-   Writing the result to the photo library — see `saving-to-the-library`
-   RAW and ProRAW, depth, bracketed, and constant color capture

## Rules

### Rule 1

Agents MUST create a new `AVCapturePhotoSettings` for every shot. `capturePhoto`
raises an exception if its `uniqueID` "matches that of any previously used settings object."
To repeat a configuration, use `AVCapturePhotoSettings(from:)`.

### Rule 2

Agents MUST choose the codec from `availablePhotoCodecTypes`, and read it only
after the output joins a session with a video source: before that, "this array is
empty."

### Rule 3

Agents MUST NOT use `isHighResolutionCaptureEnabled` or
`isHighResolutionPhotoEnabled`, deprecated in iOS 16 and macOS 13, even though the
`AVCapturePhotoOutput` page still names the first. They MUST set `maxPhotoDimensions`
on the output, to a value from the active format's `supportedMaxPhotoDimensions`,
and again on each settings object, which "defaults to the smallest dimensions
returned by supportedMaxPhotoDimensions".

### Rule 4

Agents MUST NOT set `photoQualityPrioritization` above the output's
`maxPhotoQualityPrioritization`, which is `.balanced` by default in an
`AVCaptureSession`. Requesting `.quality` therefore needs the output raised first.

### Rule 5

Agents MUST set the output's `maxPhotoDimensions`,
`maxPhotoQualityPrioritization`, and `isAutoDeferredPhotoDeliveryEnabled` before
`startRunning()`. Changing one later can rebuild the session and interrupt the
preview.

### Rule 6

Agents SHOULD use a separate delegate object for each shot, keep a strong
reference to it, and release it in `photoOutput(_:didFinishCaptureFor:error:)`,
"a good time to remove any strong references to such objects." They MUST NOT
release it in `didFinishProcessingPhoto`: a capture can have multiple results.

### Rule 7

Agents that enable `isAutoDeferredPhotoDeliveryEnabled` (iOS 17, if supported)
MUST implement `didFinishCapturingDeferredPhotoProxy`, or `capturePhoto` fails,
and keep `didFinishProcessingPhoto` for shots without a proxy. They MUST save the proxy's `fileDataRepresentation()` to the photo library
"as quickly as possible" with `PHAssetResourceType.photoProxy`, and MUST use that
type only for a proxy: on other image data it "will result in an error."

### Rule 8

Agents MUST NOT expect Live Photos while the session has an
`AVCaptureMovieFileOutput`: "A capture session can’t support both Live Photo
capture and movie file output."

### Rule 9

Agents MUST record a movie to a URL where no file exists, and on iOS MUST call
`stopRecording()` before they start the next one. They MUST wait for
`fileOutput(_:didFinishRecordingTo:from:error:)` before they use the file, and
MUST NOT assume its thread. `pauseRecording()` needs iOS 18.

## Compliant Example

```swift
// Rules 3 to 5: before startRunning(), with the output already in the session.
func prepare(_ output: AVCapturePhotoOutput, for device: AVCaptureDevice) {
    let largest = device.activeFormat.supportedMaxPhotoDimensions
        .max { Int($0.width) * Int($0.height) < Int($1.width) * Int($1.height) }
    if let largest { output.maxPhotoDimensions = largest }
    output.maxPhotoQualityPrioritization = .quality
}
// Rule 1: a new settings object for every shot.
func makeSettings(for output: AVCapturePhotoOutput) -> AVCapturePhotoSettings {
    let settings = output.availablePhotoCodecTypes.contains(.hevc)
        ? AVCapturePhotoSettings(format: [AVVideoCodecKey: AVVideoCodecType.hevc])
        : AVCapturePhotoSettings()
    settings.maxPhotoDimensions = output.maxPhotoDimensions
    settings.photoQualityPrioritization = .quality
    return settings
}
```

## Non-Compliant Example

```swift
// `settings` is a stored property, so the second tap throws. (Rule 1)
settings.isHighResolutionPhotoEnabled = true             // Rule 3: deprecated.
output.capturePhoto(with: settings, delegate: self)
```

## Dependencies

-   `knowledge.avfoundation.capture-authorization-and-session`
