"""Turns model scores into the report. All report text and thresholds live here."""
import cv2

MIN_SCORE = 0.70  # below this the result is "Not certain"; tune with evaluate.py
ALM_ALERT = 0.10  # warn about melanoma above this score even if it is not the top class
DARK, BLUR = 50, 25  # photo quality limits; tune for your camera

INFO = {
    "ALM": dict(
        name="Possible nail melanoma", en="ALM · Nail Unit Melanoma", level="urgent",
        diseases=["Acral lentiginous melanoma (skin cancer under the nail)"],
        note="Dark marks like this can also come from bruising, a mole or natural pigmentation.",
        advice="See a dermatologist soon. A biopsy is usually needed to confirm it."),
    "Blue_finger": dict(
        name="Bluish finger", en="Blue Finger · Cyanosis", level="urgent",
        diseases=["Low blood oxygen", "Heart disease", "Lung disease", "Raynaud’s disease"],
        note="Cold, nail polish or dye stains can also make a finger look blue.",
        advice="See a doctor and check your oxygen level with a pulse oximeter. If you have trouble breathing, chest pain or blue lips, go to an emergency department now."),
    "Clubbing": dict(
        name="Nail clubbing", en="Clubbing", level="doctor",
        diseases=["Lung disease", "Heart disease", "Infection", "Cancer", "Inflammatory disease"],
        note="In some people this is inherited and harmless.",
        advice="See a medicine specialist, who may order a chest X-ray or other tests."),
    "Healthy_Nail": dict(
        name="Healthy nail", en="Healthy Nail", level="ok", diseases=[],
        note="This does not mean you have no disease. The system only looks for 5 types of nail problem.",
        advice="If you have any symptoms, see a doctor whatever this result says."),
    "Nail_Psoriasis": dict(
        name="Nail psoriasis", en="Nail Psoriasis", level="doctor",
        diseases=["Nail psoriasis", "Psoriatic arthritis (PsA)"],
        note="A fungal nail infection can look very similar.",
        advice="See a dermatologist. Mention any joint pain, swelling or morning stiffness."),
    "Pitting": dict(
        name="Small pits in the nail", en="Pitting", level="doctor",
        diseases=["Nail psoriasis", "Psoriatic arthritis", "Alopecia areata", "Eczema"],
        note="Healthy people can also have a few small pits.",
        advice="See a dermatologist. Mention any skin patches, hair loss or joint pain."),
}


def photo_warnings(rgb):
    g = cv2.cvtColor(cv2.resize(rgb, (300, 300), interpolation=cv2.INTER_AREA), cv2.COLOR_RGB2GRAY)
    w = []
    if g.mean() < DARK:
        w.append("The photo is too dark. Add more light and try again.")
    if cv2.Laplacian(g, cv2.CV_64F).var() < BLUR:
        w.append("The photo may be blurry. Keep your finger still and try again.")
    return w


def build_report(scores, rgb):
    ranked = sorted(scores.items(), key=lambda kv: -kv[1])
    top, score = ranked[0]
    warnings = photo_warnings(rgb)
    if top != "ALM" and scores["ALM"] >= ALM_ALERT:
        warnings.append("Melanoma cannot be fully ruled out. If the nail has a dark mark, see a dermatologist.")
    r = dict(certain=score >= MIN_SCORE, cls=top, score=round(score * 100, 1), warnings=warnings,
             scores=[dict(name=INFO[c]["name"], en=c, pct=round(p * 100, 1)) for c, p in ranked])
    if r["certain"]:
        r.update(INFO[top])
    else:
        r.update(name="Not certain", en="Uncertain", level="unsure", diseases=[],
                 note="The model is not confident enough in any one result.",
                 advice="Take another photo in good light with one nail in the middle of the frame. If this keeps happening, see a doctor.")
    return r
