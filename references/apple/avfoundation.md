# AVFoundation

Status: Approved
Version: 1.0.0

## Metadata

``` yaml
id: reference.apple.avfoundation
artifact_type: reference
title: AVFoundation
version: 1.0.0
status: Approved
owner: Apple Agent Kit
summary: Reference index for Apple's AVFoundation, AVFAudio and AVKit pages on capture, the audio session, playback, and reading or exporting media, scoped to this domain's v1.
domain: AVFoundation
last_updated: 2026-12-24
```

## Source

https://developer.apple.com/documentation/avfaudio/avaudioapplication/requestrecordpermission(completionhandler:)
https://developer.apple.com/documentation/avfaudio/avaudiosession
https://developer.apple.com/documentation/avfaudio/avaudiosession/activate(options:completionhandler:)
https://developer.apple.com/documentation/avfaudio/avaudiosession/category-swift.struct
https://developer.apple.com/documentation/avfaudio/avaudiosession/categoryoptions-swift.struct/allowbluetooth
https://developer.apple.com/documentation/avfaudio/avaudiosession/categoryoptions-swift.struct/bluetoothhighqualityrecording
https://developer.apple.com/documentation/avfaudio/avaudiosession/interruptiontype
https://developer.apple.com/documentation/avfaudio/avaudiosession/requestrecordpermission(_:)
https://developer.apple.com/documentation/avfaudio/avaudiosession/routechangenotification
https://developer.apple.com/documentation/avfaudio/avaudiosession/setactiveoptions/notifyothersondeactivation
https://developer.apple.com/documentation/avfaudio/avaudiosession/setprefersinterruptiononroutedisconnect(_:)
https://developer.apple.com/documentation/avfaudio/handling-audio-interruptions
https://developer.apple.com/documentation/avfaudio/responding-to-audio-route-changes
https://developer.apple.com/documentation/avfoundation/avasset/init(url:)-42gl8
https://developer.apple.com/documentation/avfoundation/avassetexportsession/configureforresumableexport()
https://developer.apple.com/documentation/avfoundation/avassetexportsession/export(to:as:isolation:)
https://developer.apple.com/documentation/avfoundation/avassetexportsession/exportasynchronously(completionhandler:)
https://developer.apple.com/documentation/avfoundation/avassetexportsession/outputurl
https://developer.apple.com/documentation/avfoundation/avassetexportsession/progress
https://developer.apple.com/documentation/avfoundation/avassetexportsession/states(updateinterval:)
https://developer.apple.com/documentation/avfoundation/avassetimagegenerator/appliespreferredtracktransform
https://developer.apple.com/documentation/avfoundation/avassetimagegenerator/copycgimage(at:actualtime:)
https://developer.apple.com/documentation/avfoundation/avassetimagegenerator/dynamicrangepolicy-swift.property
https://developer.apple.com/documentation/avfoundation/avcaptureconnection/videoorientation
https://developer.apple.com/documentation/avfoundation/avcapturefileoutput/pauserecording()
https://developer.apple.com/documentation/avfoundation/avcapturefileoutput/startrecording(to:recordingdelegate:)
https://developer.apple.com/documentation/avfoundation/avcapturefileoutputrecordingdelegate/fileoutput(_:didfinishrecordingto:from:error:)
https://developer.apple.com/documentation/avfoundation/avcaptureoutput/isdeferredstartenabled
https://developer.apple.com/documentation/avfoundation/avcapturephotocapturedelegate/photooutput(_:didfinishcapturingdeferredphotoproxy:error:)
https://developer.apple.com/documentation/avfoundation/avcapturephotooutput
https://developer.apple.com/documentation/avfoundation/avcapturephotooutput/availablephotocodectypes
https://developer.apple.com/documentation/avfoundation/avcapturephotooutput/ishighresolutioncaptureenabled
https://developer.apple.com/documentation/avfoundation/avcapturephotooutput/maxphotodimensions
https://developer.apple.com/documentation/avfoundation/avcapturephotooutput/maxphotoqualityprioritization
https://developer.apple.com/documentation/avfoundation/avcapturephotosettings
https://developer.apple.com/documentation/avfoundation/avcapturephotosettings/maxphotodimensions
https://developer.apple.com/documentation/avfoundation/avcapturesession/automaticallyconfiguresapplicationaudiosession
https://developer.apple.com/documentation/avfoundation/avcapturesession/configuresapplicationaudiosessiontomixwithothers
https://developer.apple.com/documentation/avfoundation/avcapturesession/interruptionreason/videodevicenotavailableinbackground
https://developer.apple.com/documentation/avfoundation/avcapturesession/startrunning()
https://developer.apple.com/documentation/avfoundation/avplayer
https://developer.apple.com/documentation/avfoundation/avplayer/addperiodictimeobserver(forinterval:queue:using:)
https://developer.apple.com/documentation/avfoundation/avplayer/status-swift.property
https://developer.apple.com/documentation/avfoundation/avplayeraudiovisualbackgroundplaybackpolicy
https://developer.apple.com/documentation/avfoundation/avplayerlooper
https://developer.apple.com/documentation/avfoundation/configuring-your-app-for-media-playback
https://developer.apple.com/documentation/avfoundation/creating-images-from-a-video-asset
https://developer.apple.com/documentation/avfoundation/exporting-video-to-alternative-formats
https://developer.apple.com/documentation/avfoundation/loading-media-data-asynchronously
https://developer.apple.com/documentation/avfoundation/observing-playback-state-in-swiftui
https://developer.apple.com/documentation/avfoundation/requesting-authorization-to-capture-and-save-media
https://developer.apple.com/documentation/avfoundation/setting-up-a-capture-session
https://developer.apple.com/documentation/avfoundation/supporting-device-rotation-in-your-camera-app
https://developer.apple.com/documentation/avfoundation/tracking-photo-capture-progress
https://developer.apple.com/documentation/avkit/accessing-the-camera-while-multitasking-on-ipad
https://developer.apple.com/documentation/avkit/adopting-picture-in-picture-in-a-custom-player
https://developer.apple.com/documentation/avkit/adopting-picture-in-picture-in-a-standard-player
https://developer.apple.com/documentation/avkit/avcapturedevicedirectioncoordinator
https://developer.apple.com/documentation/avkit/videoplayer
https://developer.apple.com/videos/play/wwdc2023/10105/

## Purpose

Reference index for Apple's AVFoundation, AVFAudio, and AVKit sources.

## Primary Topics

- Capture: authorization, sessions, rotation, photos, and movies
- Audio session, playback, Picture in Picture, asset loading, and export

## Used By

- knowledge/avfoundation/asset-reading-and-export.md ([[knowledge/avfoundation/asset-reading-and-export]])
- knowledge/avfoundation/audio-session.md ([[knowledge/avfoundation/audio-session]])
- knowledge/avfoundation/capture-authorization-and-session.md ([[knowledge/avfoundation/capture-authorization-and-session]])
- knowledge/avfoundation/photo-and-video-capture.md ([[knowledge/avfoundation/photo-and-video-capture]])
- knowledge/avfoundation/playback.md ([[knowledge/avfoundation/playback]])
