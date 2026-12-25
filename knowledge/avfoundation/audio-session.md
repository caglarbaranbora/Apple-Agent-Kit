# Audio Session

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.avfoundation.audio-session
artifact_type: knowledge
title: Audio Session
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines AVAudioSession category and options, activation timing, the iOS 27 life-cycle notifications that replace interruptionNotification, route changes, and microphone permission through AVAudioApplication (iOS 17).
domain: AVFoundation
tags:
  - avfoundation
  - avaudiosession
  - avaudioapplication
references:
  - https://developer.apple.com/documentation/avfaudio/avaudiosession
  - https://developer.apple.com/documentation/avfaudio/avaudiosession/category-swift.struct
  - https://developer.apple.com/documentation/avfaudio/avaudiosession/activate(options:completionhandler:)
  - https://developer.apple.com/documentation/avfaudio/avaudiosession/setactiveoptions/notifyothersondeactivation
  - https://developer.apple.com/documentation/avfaudio/handling-audio-interruptions
  - https://developer.apple.com/documentation/avfaudio/avaudiosession/interruptiontype
  - https://developer.apple.com/documentation/avfaudio/responding-to-audio-route-changes
  - https://developer.apple.com/documentation/avfaudio/avaudiosession/routechangenotification
  - https://developer.apple.com/documentation/avfaudio/avaudiosession/setprefersinterruptiononroutedisconnect(_:)
  - https://developer.apple.com/documentation/avfaudio/avaudioapplication/requestrecordpermission(completionhandler:)
  - https://developer.apple.com/documentation/avfaudio/avaudiosession/requestrecordpermission(_:)
  - https://developer.apple.com/documentation/avfaudio/avaudiosession/categoryoptions-swift.struct/allowbluetooth
  - https://developer.apple.com/documentation/avfaudio/avaudiosession/categoryoptions-swift.struct/bluetoothhighqualityrecording
  - https://developer.apple.com/documentation/avfoundation/avcapturesession/automaticallyconfiguresapplicationaudiosession
  - https://developer.apple.com/documentation/avfoundation/avcapturesession/configuresapplicationaudiosessiontomixwithothers
depends_on: []
related:
  - knowledge.avfoundation.capture-authorization-and-session
last_updated: 2026-12-24
```

## Intent

This contract defines how an agent tells the system what an app's audio is for,
and how the app reacts when the system takes the audio away.

## Scope

### Included

-   Category, options, activation, interruptions, and route changes
-   Microphone permission for audio recording

### Excluded

-   `AVAudioEngine`, speech synthesis, and call audio
-   The background mode that keeps audio playing — see `playback`

## Rules

### Rule 1

Agents MUST set a category. The default session disallows recording, and the
Ring/Silent switch and the lock screen silence it. Use `.playback` when sound is
central to the app, `.ambient` when the app also works with the sound off, and
`.playAndRecord` to record and play. `.record` silences playback audio.

### Rule 2

Agents MUST set the category before activation, and SHOULD activate when playback
starts, not at launch, so the app does not interrupt other audio early. When the
audio ends, they SHOULD call
`setActive(false, options: .notifyOthersOnDeactivation)`, so interrupted apps can
resume. iOS 27 adds the asynchronous `activate(options:)` and `deactivate(options:)`.

### Rule 3

On iOS, tvOS, visionOS, and watchOS 27 or later, agents MUST observe
`didBecomeInactiveNotification` and `resumptionRecommendationNotification` in new
code instead of `interruptionNotification`. Apple says they "don’t get out of sync
when the system can’t deliver an end event." Apple deprecates the old notification,
its keys, and `AVAudioSession.InterruptionType` in 27, but the iOS 27.3 compiler does
not warn about the notification. An app that also supports 26 or earlier MUST keep
`interruptionNotification` for those versions.

### Rule 4

Agents MUST treat a deactivation as an interruption only if its `source` is
`.system`, since `.app` is the app's own request. They MUST resume only for the `.shouldResume` recommendation (or, before 27, the `.shouldResume`
option), after they activate the session again.

### Rule 5

An app with its own audio engine MUST pause when the route change reason is
`.oldDeviceUnavailable`, such as unplugged headphones. Since iOS 17 the system
interrupts "active Now Playing sessions" in this case, "but doesn’t interrupt other
sessions." `routeChangeNotification` arrives on a secondary thread.

### Rule 6

To record without an `AVCaptureSession`, agents MUST use
`AVAudioApplication.requestRecordPermission()` and
`AVAudioApplication.shared.recordPermission` on iOS 17 or later. Earlier versions use
the `AVAudioSession` methods, deprecated in iOS 17. `NSMicrophoneUsageDescription` is required: without it, "the
app exits." Without permission the app "captures only silence".

### Rule 7

Agents MUST use `.allowBluetoothHFP`; Apple marks `.allowBluetooth` as deprecated.
`.bluetoothHighQualityRecording` (iOS 26) needs the `.default` mode, is not
available in the European Union, and "isn’t recommended for real-time
communication usage."

### Rule 8

An app that uses `AVCaptureSession` MUST choose who configures the audio session.
By default the capture session changes the shared one, and its "original state isn’t
restored after capture finishes." To keep other apps' audio playing during
capture, set `configuresApplicationAudioSessionToMixWithOthers` (iOS 18).

## Compliant Example

```swift
@available(iOS 27.0, *)
@MainActor
func observeSession(pause: () -> Void) async {
    for await note in NotificationCenter.default.notifications(
        named: AVAudioSession.didBecomeInactiveNotification) {
        let context = note.userInfo?[AVAudioSession.deactivationContextKey]
            as? AVAudioSession.DeactivationContext
        if context?.source == .system { pause() }
    }
}
```
A second task for `resumptionRecommendationNotification` casts `note.userInfo?[AVAudioSession.resumptionContextKey]`
to `AVAudioSession.ResumptionContext` and checks `recommendation == .shouldResume`. (Rules 3, 4)

## Non-Compliant Example

```swift
func application(_ app: UIApplication, didFinishLaunchingWithOptions o: [UIApplication.LaunchOptionsKey: Any]?) -> Bool {
    try? AVAudioSession.sharedInstance().setActive(true)              // Rules 1, 2.
    AVAudioSession.sharedInstance().requestRecordPermission { _ in }  // Rule 6.
    return true
}
```

## Dependencies

None.
