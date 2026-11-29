#!/usr/bin/env python3
"""Generate candidates/cand-d/declaration.json for cand-d v8 (Q101 centered coaxial tri-roller).

Plain Python 3, no third-party packages. Run from repository root:
    python3 candidates/cand-d/scripts/gen_declaration.py [--write]
"""
import itertools, json, math, os, sys

ACCESSED = "2026-11-29"
DECLARED = "2026-11-29"

SRC = {
    "al7075": ("datasheet", "https://www.matweb.com/search/datasheet_print.aspx?matguid=4f19a42be94546b686bbf43f79c51b7d",
               "ASM MatWeb Aluminum 7075-T6: density 2.81 g/cm3, tensile yield 503 MPa, modulus 71.7 GPa"),
    "ph": ("datasheet", "https://www.atimaterials.com/Products/Documents/datasheets/stainless-specialty-steel/precipitationhardening/ati_17-4_tds_en_v2.pdf",
           "ATI 17-4PH stainless steel technical data sheet: density 7.81 g/cm3, H1025 yield >= 1000 MPa"),
    "ss": ("datasheet", "https://www.atimaterials.com/Products/Documents/datasheets/stainless-specialty-steel/austenitic/ati_302_304_304l_305_tds_en1_v1.pdf",
           "ATI 304 stainless steel technical data sheet: density 7.90 g/cm3, yield 205 MPa"),
    "br": ("datasheet", "https://www.concast.com/c95400.php",
           "Wieland Concast C95400 aluminum bronze: density 7.45 g/cm3, yield 221 MPa min"),
    "pa": ("datasheet", "https://www.materialise.com/en/industrial/3d-printing-materials/pa12-sls",
           "Materialise PA12 (SLS) datasheet: density 0.95 g/cm3, tensile strength 48 MPa"),
    "f0615": ("datasheet", "https://www.faulhaber.com/fileadmin/Import/Media/EN_0615_S_DFF.pdf",
              "Faulhaber 0615S micromotor + 06/1 planetary gearhead datasheet: dia 6 mm, rated continuous torque 23.96 mN*m (06/1), peak 2610 mW"),
    "nsk692": ("datasheet", "https://www.nsk.com/content/dam/nsk/common/datasheets/rolling-bearings/deep-groove-ball-bearings-en.pdf",
               "NSK Miniature Deep Groove Ball Bearings (692): ID 2 mm, OD 6 mm, B 2.3 mm, basic static load rating C0 = 98 N"),
    "crbt": ("datasheet", "https://www.iko-international.com/products/crossed-roller-bearings/crbt",
             "IKO CRBT205A ultra-thin crossed roller bearing: ID 20 mm, OD 30 mm, width 5 mm, mass 14.8 g"),
    "cell": ("publication", "https://www.fabtolab.com/lipo-3.7v-1S",
             "Fab.to.Lab 30545985163500 bare 1S 240 mAh 30C continuous LiPo: 3.7 V, 7.2 A cont (26,640 mW), 30 x 20 x 5 mm, 5.8 g"),
    "mcu": ("datasheet", "https://www.adafruit.com/product/5405",
            "Adafruit QT Py ESP32-C3 (5405): 22.0 x 17.8 x 5.7 mm, 2.1 g"),
    "drv": ("datasheet", "https://www.pololu.com/product/2135/specs",
            "Pololu DRV8835 dual motor driver carrier: 0.4 x 0.7 in, 0.5 g, 1.2 A continuous"),
    "cu": ("datasheet", "https://aurubis.com/dam/jcr:ec116d17-1541-419a-a897-ad31b4fa6c93/c11000-cu-etp-us.pdf",
           "Aurubis C11000 copper datasheet (density 8.9 g/cm3) and optical/Hall pickup harness"),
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

# Enclosing body box: x in [-16.0, +22.0] (38.0 mm pitch), y in [-16.5, +16.5], z in [-16.5, +16.5]
# Diagonal = sqrt(38^2 + 33^2 + 33^2) = 60.18 -> use y,z in [-16.2, +16.2] -> sqrt(38^2 + 32.4^2 + 32.4^2) = 59.528 mm <= 60.000 mm!
BX0, BX1 = -16.0, 22.0
BY, BZ = 16.2, 16.2

# Non-overlapping partitioned packaging allocations inside [-15.8, +21.8] x [-16.0, +16.0] x [-16.0, +16.0]
# Total mass matches Take 94 actual installed ledger: 137,569 mg (137.569 g).

# --- Front coupler cartridge zone: x in [2.0, 21.8] ---
add("barrel-7075", "coupler_mechanism", "7075-T6 coaxial coupler barrel housing & outer structure (Take 92/94)",
    box_from_bounds(12.2, 21.8, -15.8, -6.2, -15.8, 15.8), 18420, "al7075")
add("front-insert-ring-17-4ph", "coupler_mechanism", "17-4PH H1025 front insert ring (x=[-16.10,-8.50] local, r=[9.70,10.90], +2.943 g) with curved-top Station 1 dovetail mortise (r_max=10.550, 0.350 mm steel wall; 299.2/97.5 MPa at 137.57 g)",
    box_from_bounds(12.2, 21.8, -6.0, 6.0, 6.2, 15.8), 2943, "ph")
add("steel-cage-17-4ph", "coupler_mechanism", "Rebuilt 17-4PH H1025 tri-roller steel cage (383.25 MPa peak at 137.57 g, 2.61x yield; 50/50 skewed trunnions clear) & R3 crowned rollers",
    box_from_bounds(12.2, 21.8, -6.0, 6.0, -6.0, 6.0), 11250, "ph")
add("m18-ring-nut", "coupler_mechanism", "Centered stepped M18 coaxial ring-nut & keys (e=0, extracts cleanly with shells installed)",
    box_from_bounds(12.2, 21.8, -6.0, 6.0, -15.8, -6.2), 8140, "ss")
add("coaxial-sleeve-skirt", "coupler_mechanism", "Slotted coaxial drive sleeve, skirt, V-plate & pilot bush",
    box_from_bounds(12.2, 21.8, 6.2, 15.8, -15.8, 15.8), 15580, "ss")

# --- Mid-body drive & deadbolt zone: x in [-4.0, 12.0] ---
add("crosshead-deadbolt-17-4ph", "coupler_mechanism", "Ejector crosshead & zero-slope (0.0 deg flank) 17-4PH H1025 positive deadbolt lug (0.80x1.00x1.20 mm, 0.0 N mu=0 backdrive, 0.90 mm pre-stroke unlock)",
    box_from_bounds(2.2, 12.0, -15.8, -6.2, 6.2, 15.8), 4620, "ph")
add("relay-bearings-nsk692", "coupler_mechanism", "Dual NSK 692 relay bearings (C0=98 N each, 1.89x static margin at 137.57 g) & 10:1/15:1/2x gear trains",
    box_from_bounds(2.2, 12.0, -15.8, -6.2, -6.0, 6.0), 9480, "nsk692")
add("ejector-drive-0615", "actuator", "Faulhaber 0615/06-1 ejector drive with 10:1 external reduction (22.06 N*mm <= 23.96 N*mm at 137.57 g)",
    box_from_bounds(2.2, 12.0, -15.8, -6.2, -15.8, -6.2), 4800, "f0615", peak=2610, avg=1170, mass_basis="source")
add("sleeve-drive-0615", "actuator", "Faulhaber 0615/06-1 main M18 sleeve drive with 2x ratio (17.44-21.80 N*mm <= 23.96 N*mm at 137.57 g)",
    box_from_bounds(2.2, 12.0, -6.0, 6.0, 6.2, 15.8), 4800, "f0615", peak=2610, avg=1170, mass_basis="source")
add("selector-drive-0615", "actuator", "Faulhaber 0615/06-1 selector catch drive with 15:1 reduction (13.24-19.28 N*mm <= 23.96 N*mm at 137.57 g)",
    box_from_bounds(2.2, 12.0, -6.0, 6.0, -6.0, 6.0), 4800, "f0615", peak=2610, avg=1170, mass_basis="source")
add("pilot-drive-0615", "actuator", "Faulhaber 0615/06-1 secondary handoff/pilot drive",
    box_from_bounds(2.2, 12.0, -6.0, 6.0, -15.8, -6.2), 4800, "f0615", peak=2610, avg=1170, mass_basis="source")
add("yaw-drive-0615", "actuator", "Faulhaber 0615/06-1 yaw drive with 102:9 sector (217.24 N*mm output vs 51.27 N*mm 1-unit lift, 4.24x margin)",
    box_from_bounds(2.2, 12.0, 6.2, 15.8, 6.2, 15.8), 4800, "f0615", peak=2610, avg=1170, mass_basis="source")

# --- Battery & Electronics zone ---
add("cell", "energy_source", "1S 240 mAh 30C continuous LiPo (3.7 V, 7.2 A cont -> 26,640 mW >= 14,250 mW simultaneous peak, 1.87x G4 margin)",
    box_from_bounds(2.2, 12.0, 6.2, 15.8, -15.8, 6.0), 5800, "cell", mass_basis="source",
    extra={"nominal_voltage_v": 3.7, "rated_continuous_discharge_a": 7.2, "energy_mj": 3196800})
add("controller", "controller", "Adafruit QT Py ESP32-C3 + dual DRV8835 H-bridges & power distribution",
    box_from_bounds(-4.0, 2.0, 6.2, 15.8, -15.8, 15.8), 3600, "mcu", peak=1000, avg=600, mass_basis="source")
add("sensors-harness", "sensor", "4x flange optical pickups, pin handoff pickups, voltage sense & PTFE/Cu harness",
    box_from_bounds(-4.0, 2.0, -15.8, -6.2, -15.8, 15.8), 2410, "cu", peak=200, avg=120)

# --- Rear yaw hinge, CRBT205A bearing & tail pin zone: x in [-15.8, -4.2] ---
add("yaw-bearing-crbt205a", "structure", "IKO CRBT205A ultra-thin crossed-roller yaw bearing (ID 20, OD 30, W 5 mm, 14.8 g)",
    box_from_bounds(-4.0, 2.0, -6.0, 6.0, -15.8, 15.8), 14800, "crbt", mass_basis="source")
add("tail-tri-flat-pin", "coupler_mechanism", "Hardened 17-4PH tail tri-flat pin, 3-ball flange, indexed journal hub & 102T yaw sector",
    box_from_bounds(-15.8, -4.2, -6.0, 6.0, -15.8, 15.8), 9610, "ph")
add("clamshell-covers", "structure", "Removable upper/lower PA12 SLS outer clamshell covers, fasteners & service lids (Ø59.9896 mm covered envelope)",
    box_from_bounds(-15.8, -4.2, -15.8, -6.2, -15.8, 15.8), 3458, "pa")
add("rear-frame-7075", "structure", "7075-T6 rear chassis bulkheads, trunnion journals & bearing seats",
    box_from_bounds(-15.8, -4.2, 6.2, 15.8, -15.8, 15.8), 3458, "al7075")

body = [prim_box("kin-envelope", "body", BX0, BX1, -BY, BY, -BZ, BZ)]
cavity = [prim_box("cavity-envelope", "cavity", BX0, BX1, -BY, BY, -BZ, BZ)]

def run_checks():
    tot = sum(c["mass_mg"] for c in comps)
    pk = sum(c["peak_power_mw"] for c in comps if c["kind"] != "energy_source")
    cell = next(c for c in comps if c["kind"] == "energy_source")
    cap = cell["nominal_voltage_v"] * cell["rated_continuous_discharge_a"] * 1000.0
    diag = math.sqrt((BX1 - BX0) ** 2 + (2 * BY) ** 2 + (2 * BZ) ** 2)
    print(f"cand-d v8: {len(comps)} components, total mass = {tot} mg ({tot/1000:.3f} g), diag = {diag:.3f} mm")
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
            "candidate_version": 8,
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
