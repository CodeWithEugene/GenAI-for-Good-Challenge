import sys; sys.path.insert(0, '5.scripts')
from mqa.core import Question, Retrieval, Sources, manifest
from mqa.families import transit_reports

NAMES = ("kenya.pdf", "kenya.html", "accra.pdf", "accra.html", "burgos.pdf", "burgos.html", "SourceGuide.md")
IDS = tuple(sid for sid, r in manifest().items() if r["Original_File"] in NAMES)

CASES = {
    "36603af3 national time": ("Using the detailed results rather than the rounded hours in the abstract, how much shorter is "
                               "national mean travel time in the pragmatic scenario than in walking only, in minutes and as a "
                               "percentage?", "Macharia et al. (2021), supplied paper."),
    "3d73a427 population": ("For the pragmatic scenario, what national figures should I quote for people within one hour and "
                            "people outside two hours? Give both population counts and percentages. Are those complementary "
                            "groups?", "Macharia et al. (2021), supplied paper."),
    "d05d2011 two-hour list": ("Which counties join the more-than-two-hour mean-travel-time list when the paper moves from "
                               "vehicle only to its pragmatic scenario?", "Macharia et al. (2021), supplied paper."),
    "70257725 sdg years": ("For the SDG comparison, were electricity connectivity and under-five mortality both measured in "
                           "2019? Which one was the non-significant correlation?", "Macharia et al. (2021), supplied paper."),
    "e8127164 home green gap": ("Can you reconcile the number of households with green space at home with the total across the "
                                "five home-green-space type rows? Please flag any gap rather than inventing an extra category.",
                                "Amegah et al. (2023), supplied paper."),
    "839480ab not suitable": ("How many respondents selected “not suitable for children to play” as their reason for not "
                              "using a local green space? Would they all fit in a hypothetical 150-person outreach pilot, and "
                              "what share of non-users do they represent?", "Amegah et al. (2023), supplied paper."),
    "93b6b84e headline": ("I need a headline for the whole Accra household sample. What percentage actually reported using a "
                          "community green space, and why is that not the 9.5% in the table?", "Amegah et al. (2023), supplied paper."),
    "ef3377fa tree pits": ("For the walking approach, should we describe tree pits and manhole covers as having the same "
                           "reported condition? Give the figures for each.", "Elorduy et al. (2025), supplied paper."),
    "54cc3f4c counts": ("How many checklist requirements are critical and non-critical, and how are they split between reaching "
                        "the stop and the stop itself?", "Elorduy et al. (2025), supplied paper."),
    "de16b9dc 297": ("The results say 68.91% meet all critical access requirements, or 73.33% after excluding the unidentified "
                     "stops. What single whole-number count is consistent with both rounded percentages, and what are the two "
                     "denominators?", "Elorduy et al. (2025), supplied paper."),
}

out = []
for name, (question, context) in CASES.items():
    q = Question("x", "c", "transport", question, context, IDS)
    R = Retrieval()
    transit_reports.retrieve(q, Sources(q.source_ids), R)
    out.append(f"CHECK {name} answer: {' '.join(R.answers)[:230]}")
    for t, s, loc, claim in R.evidence:
        if any(k in claim for k in ("S1 =", "adds", "3.2 M", "406", "543", "600", "CA 5", "73.33")):
            out.append(f"CHECK {name} evidence {t}: {claim[:100]}")
print("\n".join(out)[:3900])
