"""
exp_001 — K-3.1 Relative Distance Perturbation
Static Stability Margin (signed distance to support-polygon boundary)
Lunar Surface Rover — numerical simulation
"""
import numpy as np


def support_polygon(contact_points):
    """Return the support triangle (Nx2 array) from 3+ contact points."""
    pts = np.asarray(contact_points, dtype=float)
    if pts.shape[0] < 3:
        raise ValueError("Need at least 3 contact points to define a support polygon.")
    return pts[:, :2]


def _signed_distance_point_to_edge(point, a, b):
    """Signed distance from point to edge ab. Positive = inside (left of directed edge)."""
    ab = b - a
    ap = point - a
    cross = ab[0] * ap[1] - ab[1] * ap[0]
    norm = np.linalg.norm(ab)
    if norm == 0.0:
        raise ValueError("Degenerate edge in support polygon.")
    return cross / norm


def stability_margin(com_xy, contact_points, ensure_ccw=True):
    """
    Signed minimum distance from COM projection to the support-polygon boundary.
    Positive: COM projection inside polygon.
    Zero:     on boundary.
    Negative: outside.
    """
    poly = support_polygon(contact_points)
    com = np.asarray(com_xy, dtype=float)

    if ensure_ccw:
        # Ensure CCW ordering so that "inside" gives positive cross products.
        x = poly[:, 0]
        y = poly[:, 1]
        signed_area = 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)
        if signed_area < 0:
            poly = poly[::-1]

    n = poly.shape[0]
    distances = []
    for i in range(n):
        a = poly[i]
        b = poly[(i + 1) % n]
        distances.append(_signed_distance_point_to_edge(com, a, b))
    return float(np.min(distances))


def build_rover(com_height=0.30, base_radius=0.25):
    """
    Simple 3-contact rover model.
    Contact points form an equilateral triangle of circumradius base_radius.
    COM projection at centroid; COM height above contact plane = com_height.
    """
    angles = np.deg2rad([90.0, 210.0, 330.0])
    contacts = np.column_stack([base_radius * np.cos(angles),
                                base_radius * np.sin(angles)])
    com_xy = contacts.mean(axis=0)
    return {
        "contact_points": contacts,
        "com_xy": com_xy,
        "com_height": com_height,
    }


def apply_k31_perturbation(rover, delta_d=0.05, direction_deg=0.0):
    """
    K-3.1: relative distance change between a reference contact point
    and the COM projection. The reference contact is shifted by delta_d
    along the given direction (in the contact plane).
    """
    rover_p = {k: (v.copy() if hasattr(v, "copy") else v)
               for k, v in rover.items()}
    contacts = rover_p["contact_points"].copy()

    # Reference contact = contact 0. Shift only its projection distance
    # relative to the COM, by moving it along the specified direction.
    theta = np.deg2rad(direction_deg)
    shift = np.array([delta_d * np.cos(theta), delta_d * np.sin(theta)])
    contacts[0] = contacts[0] + shift

    rover_p["contact_points"] = contacts
    rover_p["perturbation"] = {"delta_d": delta_d,
                               "direction_deg": direction_deg,
                               "reference_contact": 0}
    return rover_p


def run_simulation(rover, steps=200):
    """
    Return an array of stability-margin values along a nominal trajectory.
    Nominal trajectory: COM projection follows a small deterministic path
    within the support polygon (no perturbation). Perturbed run injects
    the K-3.1 shift at t=0 and keeps it fixed.
    """
    margins = np.empty(steps, dtype=float)
    base_com = rover["com_xy"].copy()
    contacts = rover["contact_points"]

    # Small circular drift of COM projection (amplitude 0.05 m) to exercise
    # the margin over a range of positions, deterministic and repeatable.
    amplitude = 0.05
    for k in range(steps):
        t = 2.0 * np.pi * k / steps
        com_k = base_com + amplitude * np.array([np.cos(t), np.sin(t)])
        margins[k] = stability_margin(com_k, contacts)
    return margins


def summarize(margins):
    return {
        "min": float(np.min(margins)),
        "max": float(np.max(margins)),
        "mean": float(np.mean(margins)),
        "std": float(np.std(margins)),
        "n_negative": int(np.sum(margins < 0.0)),
    }
