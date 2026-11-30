#!/usr/bin/env python3
"""Generate candidates/cand-d/declaration.json for cand-d v9 (Q103 2-motor desmodromic 3-dog coupler).

Plain Python 3, no third-party packages. Run from repository root:
    python3 candidates/cand-d/scripts/gen_declaration.py [--write]
"""
import json, math, os, sys

ACCESSED = "2026-11-30"
DECLARED = "2026-11-30"

SRC = {
    "al7075": ("datasheet", "https://www.matweb.com/search/datasheet_print.aspx?matguid=4f19a42be94546b686bbf43f79c51b7d",
               "ASM MatWeb Aluminum 7075-T6: density 2.81 g/cm3, tensile yield 503 MPa, modulus 71.7 GPa"),
    "ph": ("datasheet", "https://www.atimaterials.com/Products/Documents/datasheets/stainless-specialty-steel/precipitationhardening/ati_17-4_tds_en_v2.pdf",
           "ATI 17-4PH stainless steel technical data sheet: density 7.81 g/cm3, H1025 yield >= 1000 MPa"),
    "br": ("datasheet", "https://www.concast.com/c95400.php",
           "Wieland Concast C95400 aluminum bronze: density 7.45 g/cm3, yield 221 MPa min"),
    "pa": ("datasheet", "https://www.materialise.com/en/industrial/3d-printing-materials/pa12-sls",
           "Materialise PA12 (SLS) datasheet: density 0.95 g/cm3, tensile strength 48 MPa"),
    "f0615": ("datasheet", "https://www.faulhaber.com/fileadmin/Import/Media/EN_0615_S_DFF.pdf",
              "Faulhaber 0615S micromotor + 06/1 planetary gearhead datasheet: dia 6 mm, rated continuous torque 23.96 mN*m (06/1), peak 2610 mW"),
    "cell": ("publication", "https://www.fabtolab.com/lipo-3.7v-1S",
             "Fab.to.Lab 30545985163500 bare 1S 240 mAh 30C continuous LiPo: 3.7 V, 7.2 A cont (26,640 mW), 30 x 20 x 5 mm"),
    "mcu": ("datasheet", "https://www.adafruit.com/product/5405",
            "Adafruit QT Py ESP32-C3 (5405) + dual DRV8835 driver electronics & PCB"),
    "cu": ("datasheet", "https://aurubis.com/dam/jcr:ec116d17-1541-419a-a897-ad31b4fa6c93/c11000-cu-etp-us.pdf",
           "Aurubis C11000 copper harness & optical/limit pickups"),
}

QI = [1.0, 0.0, 0.0, 0.0]

def um(v):
    return int(round(v * 1000.0))

def box_from_bounds(x0, x1, y0, y1, z0, z1):
    return ([(x1 - x0) / 2.0, (y1 - y0) / 2.0, (z1 - z0) / 2.0],
            [(x0 + x1) / 2.0, (y0 + y1) / 2.0, (z0 + z1) / 2.0], QI)

def prim_box(pid, role, x0, x1, y0, y1, z0, z1):
    he, c, q = box_from_bounds(x0, x1, y0, y1, z0, z1)
    return {"id": pid, "kind": "box", "half_extent_um": [um(v) for v in he],
            "pose": {"position_um": [um(v) for v in c], "orientation": q}, "role": role}

comps = []

def add(cid, kind, desc, box, mass_mg, src, peak=0, avg=0, mass_basis="derived",
        dim_basis="derived", power_basis="derived", extra=None):
    he, c, q = box
    e = {
        "id": cid,
        "kind": kind,
        "description": desc,
        "mass_mg": int(mass_mg),
        "mass_basis": mass_basis,
        "box": {"half_extent_um": [um(v) for v in he], "pose": {"position_um": [um(v) for v in c], "orientation": q}},
        "dimension_basis": dim_basis,
        "peak_power_mw": int(peak),
        "average_power_mw": int(avg),
        "power_basis": power_basis,
    }
    if mass_basis == "derived":
        vol_mm3 = 8.0 * he[0] * he[1] * he[2]
        rho = (mass_mg * 1e-6) / (vol_mm3 * 1e-9)
        e["derivation"] = {"density_kg_m3": round(rho, 3), "volume_m3": vol_mm3 * 1e-9}
    k, url, title = SRC[src]
    e["source"] = {"kind": k, "url": url, "accessed": ACCESSED, "title": title}
    if extra:
        e.update(extra)
    comps.append(e)

# Enclosing body box: x in [-16.0, +22.0] (38.0 mm pitch), y,z in [-16.2, +16.2] -> diag = 59.528 mm <= 60.0 mm
# Covered Take 102b 3D enclosing sphere across all poses = Ø59.6400 mm <= 60.0 mm.
BX0, BX1 = -16.0, 22.0
BY, BZ = 16.2, 16.2

# Non-overlapping partitioned packaging allocations inside [-15.8, +21.8] x [-16.0, +16.0] x [-16.0, +16.0]
# Total mass matches Take 102b exact CAD ledger: 66,582 mg (66.581719 g).

# --- Front coupler head zone: x in [8.2, 21.8] ---
add("funnel-barrel-17-4ph", "coupler_mechanism",
    "17-4PH H1025 45-deg open funnel & 3 radial dog guides with shifted 0.55 mm thickened slot lip (38.10 MPa FE peak)",
    box_from_bounds(8.2, 21.8, -15.8, -6.2, -15.8, 15.8), 8305, "ph")
add("locking-dogs-17-4ph", "coupler_mechanism",
    "3x radial 17-4PH H1025 locking dogs & axial follower pins (54.77 MPa FE peak)",
    box_from_bounds(8.2, 21.8, -6.0, 6.0, 6.2, 15.8), 799, "ph")
add("cam-track-plate-17-4ph", "coupler_mechanism",
    "17-4PH H1025 closed-track desmodromic concentric-dwell cam plate & bronze sleeves (0.055 mm PARK stop)",
    box_from_bounds(8.2, 21.8, -6.0, 6.0, -6.0, 6.0), 4968, "ph")
add("worm-wheel-108t-c95400", "coupler_mechanism",
    "C95400 aluminum bronze 108T worm wheel (m=0.25 mm, 6 mm face) & drum rear journal",
    box_from_bounds(8.2, 21.8, -6.0, 6.0, -15.8, -6.2), 11857, "br")
add("ejector-fork-crowns", "coupler_mechanism",
    "Pinless axially-inserted 17-4PH split ejector fork, radial pins, C95400 driving/return face crowns & straps",
    box_from_bounds(8.2, 21.8, 6.2, 15.8, -15.8, 15.8), 4396, "br")

# --- Mid-body drives, battery & electronics zone: x in [-4.0, 8.0] ---
add("worm-miter-drive-17-4ph", "coupler_mechanism",
    "17-4PH single-start self-locking worm (d1=3.0 mm, lambda=4.764 deg, self-locks mu=0.12-0.23), miter bevels, bushes & collars",
    box_from_bounds(-3.8, 8.0, -15.8, -6.2, 6.2, 15.8), 825, "ph")
add("coupler-drive-0615", "actuator",
    "Faulhaber 0615/06-1 coupler actuator (2,610 mW peak; 607.52 N*mm worm output vs 58.89-78.85 nominal / 409.41 adverse)",
    box_from_bounds(-3.8, 8.0, -15.8, -6.2, -6.0, 6.0), 2500, "f0615", peak=2610, avg=1170, mass_basis="source")
add("yaw-drive-0615", "actuator",
    "Faulhaber 0615/06-1 yaw actuator (2,610 mW peak) driving compound bronze/steel yaw gear train",
    box_from_bounds(-3.8, 8.0, -15.8, -6.2, -15.8, -6.2), 2500, "f0615", peak=2610, avg=1170, mass_basis="source")
add("cell", "energy_source",
    "1S 240 mAh 30C continuous LiPo cell (3.7 V, 7.2 A cont -> 26,640 mW >= 6,420 mW simultaneous peak, 4.15x G4 margin) + PA12 cradle",
    box_from_bounds(-3.8, 8.0, -6.0, 6.0, -15.8, 15.8), 6794, "cell", mass_basis="source",
    extra={"nominal_voltage_v": 3.7, "rated_continuous_discharge_a": 7.2, "energy_mj": 3196800})
add("controller", "controller",
    "ESP32-C3 MCU, dual motor driver ICs, FR4 PCB & PA12 standoffs",
    box_from_bounds(-3.8, 8.0, 6.2, 15.8, 2.0, 15.8), 1048, "mcu", peak=1000, avg=600, mass_basis="source")
add("sensors-harness", "sensor",
    "Cam optical head, yaw readhead, fork end switch & routed Cu harnesses",
    box_from_bounds(-3.8, 8.0, 6.2, 15.8, -15.8, 1.8), 98, "cu", peak=200, avg=120)

# --- Rear yaw hinge, structure, covers & tail zone: x in [-15.8, -4.0] ---
add("tail-stud-vkeys-17-4ph", "coupler_mechanism",
    "Hardened 17-4PH H1025 tail stud with 3 V-keys & -3 deg undercut locking shoulder (14.19 MPa FE peak)",
    box_from_bounds(-15.8, -4.2, -6.0, 6.0, -15.8, 15.8), 6551, "ph")
add("yaw-train-spindle", "structure",
    "17-4PH yaw spindle, compound steel/bronze yaw gears, bushes, thrust collars & fasteners",
    box_from_bounds(-15.8, -4.2, -15.8, -6.2, 2.0, 15.8), 3551, "ph")
add("chassis-frame-7075", "structure",
    "7075-T6 front metal frame, head upper casting, yoke, pivot fork/caps, saddles & machined chassis tie",
    box_from_bounds(-15.8, -4.2, -15.8, -6.2, -15.8, 1.8), 7378, "al7075")
add("clamshell-covers-pa12", "structure",
    "Removable upper & lower PA12 SLS outer covers & 4x cover screws (Ø59.6400 mm covered continuous sphere)",
    box_from_bounds(-15.8, -4.2, 6.2, 15.8, -15.8, 15.8), 5012, "pa")

body = [prim_box("kin-envelope", "body", BX0, BX1, -BY, BY, -BZ, BZ)]
cavity = [prim_box("cavity-envelope", "cavity", BX0, BX1, -BY, BY, -BZ, BZ)]

def run_checks():
    tot = sum(c["mass_mg"] for c in comps)
    pk = sum(c["peak_power_mw"] for c in comps if c["kind"] != "energy_source")
    cell = next(c for c in comps if c["kind"] == "energy_source")
    cap = cell["nominal_voltage_v"] * cell["rated_continuous_discharge_a"] * 1000.0
    diag = math.sqrt((BX1 - BX0) ** 2 + (2 * BY) ** 2 + (2 * BZ) ** 2)
    print(f"cand-d v9: {len(comps)} components, total mass = {tot} mg ({tot/1000:.3f} g), diag = {diag:.3f} mm")
    print(f"G4 peak power = {pk} mW vs {cap:.0f} mW source (margin {cap/pk:.2f}x)")
    return tot

if __name__ == "__main__":
    tot = run_checks()
    if "--write" in sys.argv:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "declaration_text.json")) as f:
            text = json.load(f)
        decl = {
            "schema_version": 1,
            "candidate_id": "cand-d",
            "candidate_version": 9,
            "family": "B",
            "declared_on": DECLARED,
            "author": text["author"],
            "summary": text["summary"],
            "stowed_geometry": {"primitives": body + cavity},
            "chain_geometry": {"primitives": body},
            "components": comps,
            "mass_budget": {"total_mass_mg": tot},
            "assembly_access": {"statement": text["assembly_access"]},
            "coupler_sites": [
                {"id": "site-head", "position_um": [um(BX1), 0, 0], "normal": [1.0, 0.0, 0.0], "mount": text["mount_head"]},
                {"id": "site-tail", "position_um": [um(BX0), 0, 0], "normal": [-1.0, 0.0, 0.0], "mount": text["mount_tail"]},
            ],
            "chain": {"head_site": "site-head", "tail_site": "site-tail", "rest_orientation": QI, "mating_roll_deg": [0]},
            "retention": text["retention"],
            "alignment": text["alignment"],
            "limitations": text["limitations"],
        }
        path = os.path.join(here, "..", "declaration.json")
        with open(path, "w") as f:
            json.dump(decl, f, indent=2)
            f.write("\n")
        print("wrote", os.path.normpath(path))
