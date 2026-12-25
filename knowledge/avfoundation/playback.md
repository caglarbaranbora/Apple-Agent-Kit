# Playback

Status: Approved Version: 1.0.0

## Metadata

``` yaml
id: knowledge.avfoundation.playback
artifact_type: knowledge
title: Playback
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Defines playing media with AVPlayer -- choosing VideoPlayer, AVPlayerViewController or AVPlayerLayer, observing state with Observation (iOS 26) or KVO, time observers, looping, background audio, and Picture in Picture.
domain: AVFoundation
tags:
  - avplayer
  - picture-in-picture
references:
  - https://developer.apple.com/documentation/avkit/videoplayer
  - https://developer.apple.com/documentation/avfoundation/avplayer
  - https://developer.apple.com/documentation/avfoundation/observing-playback-state-in-swiftui
  - https://developer.apple.com/documentation/avfaudio/handling-audio-interruptions
  - https://developer.apple.com/documentation/avfoundation/avplayer/status-swift.property
  - https://developer.apple.com/documentation/avfoundation/avplayer/addperiodictimeobserver(forinterval:queue:using:)
  - https://developer.apple.com/documentation/avfoundation/avplayerlooper
  - https://developer.apple.com/documentation/avfoundation/configuring-your-app-for-media-playback
  - https://developer.apple.com/documentation/avfoundation/avplayeraudiovisualbackgroundplaybackpolicy
  - https://developer.apple.com/documentation/avkit/adopting-picture-in-picture-in-a-standard-player
  - https://developer.apple.com/documentation/avkit/adopting-picture-in-picture-in-a-custom-player
depends_on:
  - knowledge.avfoundation.audio-session
related:
  - knowledge.avfoundation.asset-reading-and-export
last_updated: 2026-12-24
```

## Intent

This contract defines how an agent plays media and keeps the interface in step.

## Scope

### Included

-   Player views, state and time, looping, background audio, Picture in Picture (PiP)

### Excluded

-   Category, activation, and interruptions — see `audio-session`
-   Reading a file's duration or tracks — see `asset-reading-and-export`

## Rules

### Rule 1

Agents SHOULD present video with `VideoPlayer` in SwiftUI or
`AVPlayerViewController` in UIKit, and use `AVPlayerLayer` only for a custom
interface, which then needs its own controls.

### Rule 2

In SwiftUI, agents MUST NOT create the player as the default value of a `@State`
property. They MUST declare an optional and create it in `.task`, so that
"SwiftUI creates it only once when it first presents the view."

### Rule 3

From iOS 26 and the other version 26 releases, SwiftUI views can observe `AVPlayer`
and `AVPlayerItem`, but only if the app opts in: `AVPlayer.isObservationEnabled =
true`. Agents MUST set it at launch, before any playback object exists; a later
change throws an exception. Earlier versions need key-value observing.

### Rule 4

Agents MUST read readiness from `AVPlayerItem.status`: the player's own status
"doesn’t indicate its readiness to play a specific player item." They MUST derive
"is playing" from `timeControlStatus`, not from their own flag, because the player
also pauses for audio interruptions. A `.failed` player cannot be reused.

### Rule 5

Agents MUST use `addPeriodicTimeObserver` or `addBoundaryTimeObserver` for the
playback position, not KVO or Observation. They MUST keep the returned token and
pass it to `removeTimeObserver(_:)`: releasing it without that call "results in
undefined behavior."

### Rule 6

Agents SHOULD loop one item with `AVPlayerLooper` and an `AVQueuePlayer`. Apple's
example keeps the looper in a property and loads the asset's `duration` first.

### Rule 7

For audio in the background, agents MUST do both steps: set the `.playback`
category, and enable the "Audio, AirPlay, and Picture in Picture" background mode.
To let a video's sound continue too, set `audiovisualBackgroundPlaybackPolicy` to
`.continuesIfPossible` (iOS 15).

### Rule 8

PiP needs the same two steps; `AVPlayerViewController` then supports it. With
`AVPlayerLayer`, agents MUST check `isPictureInPictureSupported()`, keep a strong
reference to the `AVPictureInPictureController`, and enable the button from
`isPictureInPicturePossible`.

### Rule 9

Agents MUST start PiP only from a user action, "never programmatically. The App
Store review team rejects apps that fail to follow this requirement." For an
automatic start from an inline video that is the person's primary focus, set
`canStartPictureInPictureAutomaticallyFromInline`. They MUST restore the interface
in the delegate's restore method and call its completion handler with `true`.

## Compliant Example

```swift
struct PlayerScreen: View {   // App.init sets AVPlayer.isObservationEnabled = true.
    let url: URL
    @State private var player: AVPlayer?   // Rule 2: created once, in .task.
    var body: some View {
        VStack {
            if let player {
                VideoPlayer(player: player)
                Text(player.timeControlStatus == .playing ? "Playing" : "Paused")   // Rule 4.
            }
        }
        .task { if player == nil { player = AVPlayer(url: url) } }
    }
}
```

## Non-Compliant Example

```swift
struct PlayerScreen: View {
    @State private var player = AVPlayer(url: movieURL)      // Rule 2.
    var body: some View {
        VideoPlayer(player: player).onAppear {
            _ = player.addPeriodicTimeObserver(              // Rule 5: token lost.
                forInterval: interval, queue: .main) { position = $0.seconds }
        }
    }
}
```

## Dependencies

-   `knowledge.avfoundation.audio-session`
