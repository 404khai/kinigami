#!/usr/bin/env python3
"""cand-d v8 (Q101) centered coaxial tri-roller declaration text."""
import json
from pathlib import Path

ids = [
    "barrel-7075", "front-insert-ring-17-4ph", "steel-cage-17-4ph",
    "m18-ring-nut", "coaxial-sleeve-skirt", "crosshead-deadbolt-17-4ph",
    "relay-bearings-nsk692", "ejector-drive-0615", "sleeve-drive-0615",
    "selector-drive-0615", "pilot-drive-0615", "tail-tri-flat-pin"
]

t = {
    "author": "Devin (engineering lead, cand-d v8 author under Q101 delegation)",
    "summary": "Family B, cand-d v8 (Q101). Centered coaxial tri-roller coupler with 17-4PH H1025 steel cage, curved-top deepened Station 1 dovetail mortise seated in a 17-4PH H1025 front insert ring, zero-slope positive crosshead deadbolt (no springs, magnets, or SMA), dual NSK 692 relay bearings, and actual-mass (137.57 g) drive reductions (2x sleeve, 15:1 selector, 10:1 ejector, 102:9 yaw) packaged inside Q12's 60 mm enclosing sphere (Ø59.9896 mm covered in Take 92/94 3D mesh audit; Ø59.56 mm declaration envelope).",
    "assembly_access": "Assemble the 17-4PH front insert ring, 17-4PH steel cage, dual NSK 692 relay bearings, and centered M18 ring-nut cartridge coaxially from the front barrel bore. Extract/install the stepped M18 nut with both clamshells installed (Take 88/92 verified). Install the 5x Faulhaber 0615/06-1 gearmotors, CRBT205A crossed-roller yaw bearing, 102T yaw sector, QT Py ESP32-C3 controller, and 1S 240 mAh 30C LiPo through the removable upper/lower service covers (Take 86/92 verified).",
    "mount_head": "Coaxial barrel front datum at x=+22.00 mm (y=0.00, z=0.00 mm) on 7075-T6 housing with 7.60 mm 17-4PH H1025 front insert ring (x in [-16.10,-8.50] local, r in [9.70,10.90] mm) and curved-top Station 1 dovetail mortise (r_max=10.550 mm, uniform 0.350 mm outer steel wall).",
    "mount_tail": "Tail tri-flat crowned pin and 3-ball flange mounted coaxially at x=-16.00 mm (y=0.00, z=0.00 mm), mated to the 102T yaw sector / CRBT205A crossed-roller yaw hinge.",
    "retention": {
        "requires_power_to_hold": False,
        "mechanism_kind": "geometric_interlock",
        "mechanism": "Three radially captured hardened rollers in a 17-4PH H1025 steel cage (383.25 MPa peak at 137.57 g, 2.61x yield margin; 50/50 skewed trunnion corridors clear) are held behind the tail flange by a centered keyed M18 coaxial sleeve (e=0, eliminating eccentric cocking). Station 1 reaction seats into a curved-top deepened dovetail mortise in a 17-4PH H1025 front insert ring (299.22 MPa Variant A / 97.48 MPa Variant B at 137.57 g, 3.34x-10.26x H1025 yield; 0.488 MPa outer 7075 interface). Power-off passive retention is positively enforced at mu=0 by (a) a captured handoff spacer maintaining >=0.241-0.2785 mm far-bush engagement on at least one pin and blocking both residual-torque signs, and (b) a zero-slope (0.0 deg flank) 17-4PH H1025 deadbolt lug (0.80 x 1.00 x 1.20 mm) on the parked ejector crosshead (0.0 N mu=0 axial backdrive, 0.30 deg free play, 87.7x shear / 121.6x bearing SF at 75 N*mm). No spring-closed latch, magnet, or SMA is used.",
        "component_ids": ids,
        "release": {
            "bounded_independent_release": True,
            "means": "Deliberate release is powered solely by the host head in a sequenced four-step mechanical path under the full 137.57 g (W=1.3491 N) tabletop wrench box: (1) ejector pre-strokes 0.90 mm to withdraw the zero-slope deadbolt lug; (2) 15:1 selector drive rotates the catch to the release window (13.24-19.28 N*mm <= 23.96 N*mm 0615/06-1 rating); (3) 2x-ratio centered M18 sleeve drive retracts the tri-roller sleeve without eccentric cocking (17.44-21.80 N*mm <= 23.96 N*mm across service/table/fault); (4) 10:1 ejector drive with dual NSK 692 relay bearings (98 N static each, 1.89x static margin) pushes the guest clear past the pilot plane (x_guest=6.76 mm, 0.74 mm before end-of-stroke) at 22.06 N*mm (M3x0.35) / 21.85 N*mm (M3x0.25) <= 23.96 N*mm. Post-pilot, all 128/128 corners of the 6D table-load wrench box (mu=0 and 0.23) at 137.57 g escape cleanly with zero 3D Manifold mesh recontacts (min_gap >= 0.1827 mm). Independent flange/pin optical pickups report lock/unlock output state."
        }
    },
    "alignment": [
        {
            "kind": "geometric_guide",
            "description": "Coaxial chamfered pilot bore and 3-ball / tri-flat kinematic guide faces with rear taper assist; no alignment magnets.",
            "justification": "Controlled quasistatic prepositioning guides the guest tri-flat pin into the coaxial pilot bore (x in [-2.00, 0.00] local) and seats the three crowned balls against the cage and V-plate seats. Release and engagement are physical processes; an obstructed presentation is rejected by the output-state pickups rather than reported as a lock.",
            "component_ids": ["barrel-7075", "steel-cage-17-4ph", "tail-tri-flat-pin"]
        }
    ],
    "limitations": [
        "Gate 1 is paper/numerical feasibility; no physical prototype, full dynamic contact solver, fatigue life, or R10 acceptance is claimed.",
        "Takes 94-97 actual-mass structural and drive checks use conservative 1.965x rescaling of Take 91/85/88 load bounds; full 3D elastic FEA of the 0.35 mm steel insert wall and drive-train tolerance stack remains for later hardware detail design.",
        "Take 96 128-corner 6D post-pilot escape begins once the guest pin tail clears the pilot plane (x_guest = 6.76 mm); it relies on the analytic pilot-guided taper assist for x_guest < 6.76 mm.",
        "Take 94 verified zero overlaps for the Take 93 insert/deadbolt additions and inherited Take 92's 70,876 internal + 142,129 registered inter-Kin sweep counts because the exterior silhouette (Ø59.9896 mm) is unchanged.",
        "No inter-unit power transfer, autonomous capture, 5-Kin chain dynamics, or impact survival is claimed."
    ]
}

Path(__file__).with_suffix(".json").write_text(json.dumps(t, indent=1) + "\n")
