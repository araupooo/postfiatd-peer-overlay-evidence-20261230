# Claim Index

Upstream pin: 0085a1ff885d6a446369cf73a4430f75af22be55
Format: claim | citation | exact source substring checked by verify_upstream.py | harness case

- C01 | src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678 | `r.ripple.com` | bootstrap_fallback
- C02 | src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678 | `new_inbound_slot` | inbound_slot_refused
- C03 | src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678 | `newInboundEndpoint` | resource_disconnect
- C04 | src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678 | `Connect-As` | connect_as_required
- C05 | src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678 | `Unable to agree on a protocol version` | version_negotiation_fail
- C06 | src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678 | `peerReservations` | reserved_slot
- C07 | src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678 | `new_outbound_slot` | outbound_no_slot
- C08 | src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678 | `shouldRelay` | relay_skips_seen
- C09 | src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678 | `TX_REDUCE_RELAY_MIN_PEERS` | tx_reduce_relay
- C10 | src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678 | `manifestBatchWithinLimits` | manifest_overload_charge
- C11 | src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678 | `deleteIdlePeers` | idle_peer_reaped
- C12 | src/xrpld/overlay/detail/ProtocolVersion.cpp:1-300 | `supportedProtocolList` | protocol_versions_supported
- C13 | src/xrpld/overlay/detail/Handshake.cpp:1-400 | `X-Protocol-Ctl` | handshake_feature_parse

Artifacts: REPORT.md, INDEX.md, harness.py, verify_upstream.py, logs/harness.log, logs/verify.log, logs/clean-rerun.log, logs/tamper.log, MANIFEST.sha256.
