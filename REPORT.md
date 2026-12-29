# Postfiatd Peer Overlay Evidence Pack

Upstream: postfiatorg/postfiatd
Pinned commit: 0085a1ff885d6a446369cf73a4430f75af22be55
Scope: peer discovery/bootstrap, connection admission, protocol negotiation, handshake/reservations, message routing/relay, and overload controls. No Discord announcement.

## Method and limits

harness.py is a deterministic standard-library-only synthetic model of the cited source rules. It does not run postfiatd, open sockets, or prove live-network behavior. Each claim is mapped in INDEX.md to a file:line-range citation, the exact substring verify_upstream.py checks at the pin, and a harness case. A tamper run (mutated citation) is expected to fail and is logged.

## Claims

- C01: With no configured bootstrap IPs, start() falls back to well-known bootstrap servers and resolves them into the peer finder fallback strings; fixed IPs are added separately. Citation src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678; harness case bootstrap_fallback.
- C02: Inbound admission first obtains a peer-finder inbound slot; a null slot (IP limit exceeded or self-connect) refuses the connection before handshake. Citation src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678; harness case inbound_slot_refused.
- C03: Inbound endpoints are charged through the resource manager; an over-limit consumer is disconnected before a slot is granted. Citation src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678; harness case resource_disconnect.
- C04: A peer upgrade must declare Connect-As: peer, otherwise the node redirects instead of activating a peer. Citation src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678; harness case connect_as_required.
- C05: Protocol version is negotiated from the Upgrade header; failure closes the slot and returns Unable to agree on a protocol version. Citation src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678; harness case version_negotiation_fail.
- C06: Handshake verification yields the node public key; cluster members and peer reservations get a reserved slot, and activation failure redirects. Citation src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678; harness case reserved_slot.
- C07: Outbound connect checks resource usage and obtains an outbound slot; no slot means no connect attempt is started. Citation src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678; harness case outbound_no_slot.
- C08: Proposal and validation relay consult the hash router shouldRelay and skip peers already known to have the item. Citation src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678; harness case relay_skips_seen.
- C09: Transaction reduced relay keeps a minimum peer count: at or below the minimum it relays to all, above it relays to disabled peers plus a selected subset and queues the rest. Citation src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678; harness case tx_reduce_relay.
- C10: Manifest gossip is batch-bounded; oversized or invalid/untrusted excess manifests charge the sender resource fees instead of unbounded cache work. Citation src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678; harness case manifest_overload_charge.
- C11: A one-second overlay timer drives peer-finder upkeep, endpoint gossip, autoconnect, tx-queue sending and periodic idle-peer deletion. Citation src/xrpld/overlay/detail/OverlayImpl.cpp:1-1678; harness case idle_peer_reaped.
- C12: Supported protocol versions are an explicit list (2.1 and 2.2 at the pin) used to build the advertised protocol string. Citation src/xrpld/overlay/detail/ProtocolVersion.cpp:1-300; harness case protocol_versions_supported.
- C13: Handshake feature values are read from the X-Protocol-Ctl header with a bounded token parse, returning no value when absent. Citation src/xrpld/overlay/detail/Handshake.cpp:1-400; harness case handshake_feature_parse.

## Reproduce

python3 harness.py
python3 verify_upstream.py
sha256sum -c MANIFEST.sha256
