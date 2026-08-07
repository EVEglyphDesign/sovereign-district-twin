# The Sovereign District Twin

Consent, Mirror, Movement, Reconstitution — the Johnson County Twin repackaged as a two-district
governed programme, with Montreal as the tribute district.

- **Public surface:** [The Sovereign District Twin](https://eveglyphdesign.github.io/sovereign-district-twin/)
- **Controlled PDF:** [EVEglyphDesign_Sovereign_District_Twin_Charter.pdf](docs/EVEglyphDesign_Sovereign_District_Twin_Charter.pdf)
- **Repackages:** [The Johnson County Twin, EgD-JCT-HW-001 r2](https://eveglyphdesign.github.io/johnson-county-twin/)

| Field | Value |
|---|---|
| Document | EgD-SDT-001, Revision 1 · Phase 1 addendum EgD-SDT-002, Revision 1 |
| Concepts removed from EgD-JCT-HW-001 r2 | None. Four layers added around the original three |
| District 01 | Johnson County, Kansas — the proof |
| District 02 | Montreal, Québec — the tribute |
| Key ID | EgD-KEY-2026-07 |
| Governing canon | EgD-BOOT-001 · Safety first, betterment second |

## What was added

| Added | Why |
|---|---|
| **Layer zero — the Consent Register** | A person decides whether their likeness is shown at all, and to whom, at what fidelity, on which surface, for which purpose, for how long — revocable, and auditable by the subject |
| **The governed tenant** | One Azure tenant per district, held under a governance council with independent counsel, with standing subscriber read access to the audit trail |
| **The reinvestment covenant** | Surplus committed in public to the place, to technology, to data privacy, and to charitable causes in the district that produced it |
| **District 02 — Montreal** | A second district twinned as a tribute to where the ethics of this work came from |

## Phase 1 — minimal hardware, student-operated

- **Document:** EgD-SDT-002 r1 · [Phase 1 controlled PDF](docs/EVEglyphDesign_Sovereign_District_Twin_Phase1.pdf)
- **Amends** the District 02 sequencing rule in EgD-SDT-001. Phase 1 runs in Montreal, touching no civic
  camera, no person-level record, and no biometric anything.
- **Priming set:** one live music venue, one anchor room next door, one public frontage between them.
- **Operators:** John Molson School of Business students, through Concordia co-op and structured internships,
  learning sovereign enterprise AI by being accountable for it in public.

| Phase 1 | Cost |
|---|---|
| Core — one 32GB host, two 20TB drives, three filter nodes, network and power | $2,509 |
| PIA, consent-register legal review, Québec counsel opinion | $1,500 |
| Live music capture module — two 360 cameras, timecode generators, ambisonic recorder, lights, stands, mounts, case | $2,310 |
| **Phase 1 as landed**, against a Stage 1 line of $8,008 | **$6,319** |

Deferred: the $4,000 reconstruction host and GPU (rented per capture until the queue justifies it),
twenty-seven further filter nodes, BLE and LoRa zone gateways, the second capture kit and the volumetric
ring. Nothing about layer zero is deferred.

**The 3D time-stamped capture.** All devices lock to one timecode source; each segment is hashed on the
device that made it with device ID, timecode range, venue and grant references; the hash is committed to the
same append-only stamp ledger the safety beacon writes to. A performer gets an independently readable record
that a specific performance existed at a specific instant — and a revocation they can verify.

**Scale is a queue, not a purchase.** One more reconstituted business is one walkthrough on a kit already
paid for; one more filtered camera is ~$260 with no recurring fee; each cohort trains the next. Data classes
and purposes are the exception — those stop and wait for a public council resolution.

## The four layers

0. **Consent** — default is no. A grant is one audience, one fidelity, one surface, one purpose, one
   term of at most twelve months, revocable at any time with the revocation logged. No biometric
   template is ever created — no face embedding, no gait signature, no cross-camera re-identification
   key. No minor's likeness is registrable. No subscriber query returns a person.
1. **The Mirror** — every dataset a citizen could lawfully obtain, held locally, indexed, and recounted
   from disk. A takedown, a fee wall, or a schema change becomes a footnote instead of an emergency.
2. **Movement** — a filter on cameras that already exist. Video never leaves the device that owns it;
   what leaves is an anonymous vector. The aggregate is public because nothing in it is identifiable.
3. **Reconstitution** — a business walks its own space with a capture kit and the place is rebuilt inside
   the twin, navigable by voice, with seating, availability, reservations, and menus the owner controls.

## The boundary that keeps the promise intact

| Class | Treatment |
|---|---|
| Public non-person datasets | Mirrored in full |
| Person-level records | Indexed as existing, never requested, never mirrored |
| Civic camera video | Never mirrored — filtered in place, stamped on a beacon, reachable only on lawful process |
| Business interiors | Reconstituted only with the owner's consent, from their own walkthrough |
| A person's likeness | Absent unless granted under layer zero — one audience, one purpose, one surface, one term |

## The governed tenant

| Control | Commitment |
|---|---|
| Council | District authority, business association, resident seat, independent privacy counsel. The operator holds a seat, not a majority |
| Counsel | Retained by the council, not the operator; opinions published to subscribers in full |
| Residency | District 02 in Canada Central and Canada East; District 01 in United States regions. No cross-district replication |
| Keys | Customer-managed, under council control |
| Transparency | Standing subscriber read access to the audit log, schema register, consent counts, access log, and every policy change |
| Change control | New data class, purpose, or export path requires a public council resolution before provisioning |
| Exit | A district takes its tenant, data, keys, and repository and leaves |

## Envelope — District 01, unchanged

| Stage | Cost |
|---|---|
| Stage 1 — the Mirror, one filtered corridor, the beacon, the stamp ledger, the consent register standing, PIA and counsel review filed | $8,008 |
| Stage 2 — reconstitution engine, capture kits, district scale at thirty cameras | $14,320 |
| **Both stages as scoped** | **$22,328** |
| Sponsorship | $20,000 |
| The one clean lever — district from thirty filtered cameras to twenty-one | −$2,340 |
| **Programme as landed, every capability intact** | **$19,988** |

Layer zero adds no hardware. It widens the existing $1,500 records-and-counsel line in Stage 1 to
cover the privacy impact assessment and the consent-register legal review. Marginal cost of one
filtered camera: ~$260, no recurring platform fee. District 02 reuses this bill of materials,
re-priced at authorisation with FX and landed cost.

## Compliance posture

Québec requires express consent **and** a declaration to the Commission d'accès à l'information before
a biometric system is put into service, and its regulator has repeatedly found biometric deployments
fail the necessity test that consent cannot cure. This programme creates no biometric template of any
kind, so the obligation is not triggered — and the design boundary, not a filing, is what keeps it that
way. A privacy impact assessment is completed before any new data class is commissioned regardless.
PIPEDA, GDPR, and Illinois-style biometric statutes are satisfied by the same boundary.

## Build

```
python3 build.py   # two-pass page-count stamp, canon-compliant PDF
```

## Related

- [The Johnson County Twin](https://github.com/EVEglyphDesign/johnson-county-twin) — the hardware profile this charter repackages
- [ARK Midwest Watch](https://github.com/EVEglyphDesign/ark-midwest-watch) — Johnson County holdings and records lane
- [Lenexa City Center Commons](https://github.com/EVEglyphDesign/lenexa-city-center-commons) — neighbourhood front end
- [JRE Montreal Bridge](https://github.com/EVEglyphDesign/jre-montreal-bridge) — Montreal outreach lane
- [Executive Boot Contract EgD-BOOT-001](https://eveglyphdesign.github.io/eve-glyph-boot-contract/) — spend and output canon

---
© 2026 EVEglyphDesign. All rights reserved. Controlled copy.
*Pour le bien-être du peuple.*
