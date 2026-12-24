# Capture Authorization and Session

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.avfoundation.capture-authorization-and-session
artifact_type: knowledge
title: Capture Authorization and Session
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines asking for camera and microphone access, configuring and starting an AVCaptureSession away from the main actor, interruptions, deferred start (iOS 26), rotation with RotationCoordinator (iOS 17), and camera direction on devices with more than one display (iOS 27.1).
domain: AVFoundation
tags:
  - avcapturesession
  - rotationcoordinator
references:
  - https://developer.apple.com/documentation/avfoundation/requesting-authorization-to-capture-and-save-media
  - https://developer.apple.com/documentation/avfoundation/setting-up-a-capture-session
  - https://developer.apple.com/documentation/avfoundation/avcapturesession/startrunning()
  - https://developer.apple.com/documentation/avfoundation/avcapturesession/interruptionreason/videodevicenotavailableinbackground
  - https://developer.apple.com/documentation/avfoundation/avcaptureoutput/isdeferredstartenabled
  - https://developer.apple.com/documentation/avfoundation/avcaptureconnection/videoorientation
  - https://developer.apple.com/documentation/avfoundation/supporting-device-rotation-in-your-camera-app
  - https://developer.apple.com/documentation/avkit/accessing-the-camera-while-multitasking-on-ipad
  - https://developer.apple.com/documentation/avkit/avcapturedevicedirectioncoordinator
depends_on: []
related:
  - knowledge.app-store-review-guidelines.permission-usage-strings
  - knowledge.uikit.swiftui-view-representable
last_updated: 2026-12-24
```

## Intent

This contract defines how an agent gets permission to capture, runs a capture
session, and keeps its preview and output upright.

## Scope

### Included

-   Usage keys, macOS entitlements, and authorization status
-   `AVCaptureSession` setup, interruptions, rotation, and camera direction

### Excluded

-   Wording the usage strings — see `permission-usage-strings`
-   Writing the `UIViewRepresentable` around the preview — see `swiftui-view-representable`

## Rules

### Rule 1

Agents MUST add `NSCameraUsageDescription` for camera use and
`NSMicrophoneUsageDescription` for microphone use. On macOS they MUST also enable
the Camera and Audio Input entitlements. If one is missing, "the system
terminates your app."

### Rule 2

Agents MUST check `AVCaptureDevice.authorizationStatus(for:)` before they set up
the session, and call `requestAccess(for:)` only for `.notDetermined`, when the
person opens the capture feature. Sound needs its own check for `.audio`.

### Rule 3

Agents MUST wrap changes to inputs, outputs, and the preset in
`beginConfiguration()` and `commitConfiguration()`, and MUST NOT call
`startRunning()` on the main actor: it "is synchronous and blocks until the
session starts running or it fails". An actor that owns the session works.

### Rule 4

Agents MUST observe `runtimeErrorNotification`, `wasInterruptedNotification`, and
`interruptionEndedNotification`. After a background interruption, "If you don’t
explicitly call the stopRunning() method, your startRunning() request is
preserved", so the session restarts by itself in the foreground. On iPad,
multitasking stops the camera unless `isMultitaskingCameraAccessSupported` is
`true` and the app sets `isMultitaskingCameraAccessEnabled` before starting.

### Rule 5

Agents MUST NOT assume that every output is ready when `startRunning()` returns.
In apps linked on iOS 26 or later, photo and file outputs start later by default
(`isDeferredStartEnabled`). Agents MUST check `isDeferredStartSupported` before
they set it to `true`; otherwise the system raises an exception.

### Rule 6

Agents MUST NOT use `videoOrientation`, deprecated in iOS 17 and macOS 14, even
though Apple's session setup article still shows it. They MUST use
`AVCaptureDevice.RotationCoordinator` and set `videoRotationAngle`:

-   For the preview angle, create it after the layer is in a window: one created "with a `nil` preview
    layer never reports a preview angle, even after a layer becomes available."
    Create a new one for each camera change.
-   Read `videoRotationAngleForHorizonLevelPreview` for the layer's connection and
    `videoRotationAngleForHorizonLevelCapture` for each output's, then observe both
    with KVO. Apply the capture angle again after adding an output.

### Rule 7

Agents MUST NOT read the direction a camera faces from `position`, "because two
cameras that report different positions can face the same way" on a device with
more than one display. An app that captures from specific physical cameras uses
`AVCaptureDeviceDirectionCoordinator` (AVKit, iOS 27.1) with its preview view.

## Compliant Example

```swift
@MainActor
final class RotationObserver {
    private var coordinator: AVCaptureDevice.RotationCoordinator?
    private var observation: NSKeyValueObservation?
    private weak var layer: AVCaptureVideoPreviewLayer?

    // Call when the layer has joined a window, and again for each new camera.
    func start(device: AVCaptureDevice, layer: AVCaptureVideoPreviewLayer) {
        observation?.invalidate(); self.layer = layer
        let new = AVCaptureDevice.RotationCoordinator(device: device, previewLayer: layer)
        coordinator = new
        apply(new.videoRotationAngleForHorizonLevelPreview)   // Rule 6: read, then observe.
        observation = new.observe(
            \.videoRotationAngleForHorizonLevelPreview, options: .new) { [weak self] _, change in
            guard let angle = change.newValue else { return }
            MainActor.assumeIsolated { self?.apply(angle) }   // Delivered on the main queue.
        }
    }
    private func apply(_ angle: CGFloat) { layer?.connection?.videoRotationAngle = angle }
}
```

Shows the preview angle only; outputs need the capture angle.

## Non-Compliant Example

```swift
override func viewDidLoad() {   // No authorization check either (Rule 2).
    super.viewDidLoad()
    session.startRunning()                                   // Rule 3: main thread.
    previewLayer.connection?.videoOrientation = .portrait    // Rule 6: deprecated.
}
```

## Dependencies

None.
